#!/usr/bin/env python3
"""Build matching question/MS booklets using the approved layout and explicit page mapping."""
import argparse
import copy
import hashlib
import html
import io
import json
import shutil
import zipfile
from pathlib import Path
import fitz
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from scope_markers import validate_parts, draw_scope_marks, validate_marker_coverage
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ASSETS = Path(__file__).resolve().parent.parent / 'assets'
FONT_R, FONT_B = ASSETS/'DejaVuSans.ttf', ASSETS/'DejaVuSans-Bold.ttf'
BLUE, TEAL, PALE, GRAY = map(colors.HexColor, ['#13384A', '#168477', '#EAF4F2', '#51636C'])


def esc(value):
    return html.escape(str(value), quote=True)


def span(nums):
    nums = sorted(set(nums))
    if not nums:
        return '-'
    if len(nums) > 1 and nums == list(range(nums[0], nums[-1]+1)):
        return f'{nums[0]}-{nums[-1]}'
    return ', '.join(map(str, nums))


def register_fonts():
    pdfmetrics.registerFont(TTFont('EmbedSans', str(FONT_R)))
    pdfmetrics.registerFont(TTFont('EmbedSans-Bold', str(FONT_B)))
    pdfmetrics.registerFontFamily('EmbedSans', normal='EmbedSans', bold='EmbedSans-Bold', italic='EmbedSans', boldItalic='EmbedSans-Bold')


def ins(page, point, text, size=8, bold=False, color=(.25,.36,.40)):
    # Refuse clipping; caller can shorten metadata or reserve a larger header.
    font = 'EmbedSans-Bold' if bold else 'EmbedSans'
    if pdfmetrics.stringWidth(text, font, size) > page.rect.width-point[0]-20:
        raise ValueError(f'Header/footer is too long for the page: {text}')
    page.insert_text(point, text, fontsize=size, fontname='EmbeddedBold' if bold else 'EmbeddedSans',
                     fontfile=str(FONT_B if bold else FONT_R), color=color)


class Compiler:
    def __init__(self, project, selection, manifest, source_root):
        self.c, self.rows = project, copy.deepcopy(selection)
        self.root = source_root.resolve()
        self.missing = [m for m in manifest if m.get('status', 'ok') != 'ok']
        if self.missing and not project.get('allow_missing_sources', False):
            raise ValueError('Failed sources exist; resolve them or explicitly set allow_missing_sources and describe the gap')
        self.files = {m['file_name']: dict(m) for m in manifest if m.get('status', 'ok') == 'ok'}
        if len(self.files) != sum(m.get('status', 'ok') == 'ok' for m in manifest):
            raise ValueError('Duplicate source file_name')
        if not self.rows:
            raise ValueError('Selection is empty: report no matches instead of fabricating a booklet')
        if len({r['id'] for r in self.rows}) != len(self.rows):
            raise ValueError('Duplicate T-ID')
        self.cache = {}
        for name, m in self.files.items():
            if Path(name).name != name:
                raise ValueError('file_name must be a basename')
            p = (self.root / m['path']).resolve()
            if not p.is_relative_to(self.root):
                raise ValueError(f'Source path outside root: {name}')
            data = p.read_bytes()
            digest = hashlib.sha256(data).hexdigest()
            if m.get('sha256') and digest != m['sha256']:
                raise ValueError(f'Source checksum changed: {name}')
            d = fitz.open(p)
            m.update(bytes=len(data), pages=len(d), sha256=digest)
            self.cache[name] = d
        for r in self.rows:
            validate_parts(r)
            if not r['qp_pages'] or not r['ms_clips'] or not r['sources']:
                raise ValueError(f'Incomplete question mapping: {r["id"]}')
            if r['marks'] < 0 or r['session'] not in self.c['sessions']:
                raise ValueError(f'Invalid marks/session: {r["id"]}')
            for src in r['sources']:
                for kind in ('qp', 'ms'):
                    m = self.files[src[kind]['file_name']]
                    if m['kind'] != kind or m['variant'] != src['variant'] or m['session'] != r['session']:
                        raise ValueError(f'QP/MS identity mismatch: {r["id"]}')
                    pages = src.get('qp_pages', r['qp_pages']) if kind == 'qp' else src['ms_pages']
                    if any(p < 1 or p > m['pages'] for p in pages):
                        raise ValueError(f'Invalid source page: {r["id"]}')
            if set(r['variants']) != {s['variant'] for s in r['sources']}:
                raise ValueError(f'Variant mapping differs: {r["id"]}')
            if {cl['page'] for cl in r['ms_clips']} != set(r['sources'][0]['ms_pages']):
                raise ValueError(f'MS crop pages differ from the source index: {r["id"]}')
        self.stats = {'questions': len(self.rows), 'marks': sum(r['marks'] for r in self.rows),
                      'papers': sum(m['kind'] == 'qp' for m in self.files.values()),
                      'source_pdfs': len(self.files), 'occurrences': sum(len(r['sources']) for r in self.rows)}
        self.stats.update(target_marks=sum(r['target_marks'] for r in self.rows),
                          extra_marks=sum(r['extra_marks'] for r in self.rows),
                          target_parts=sum(p['scope']=='target' for r in self.rows for p in r['scope_parts']),
                          extra_parts=sum(p['scope']=='extra' for r in self.rows for p in r['scope_parts']))
        self.marker_records={'qp': [], 'ms': []}

    def footer(self, c, doc):
        c.setStrokeColor(colors.HexColor('#DAE4E7')); c.line(36,40,559,40)
        c.setFont('EmbedSans',8); c.setFillColor(GRAY)
        label = f'{self.c["course_label"]} | {self.c["unit_label"]} | Checked {self.c["checked_label"]}'
        c.drawString(36,26,label); c.drawRightString(559,26,str(doc.page))

    def front(self, kind, count):
        buf = io.BytesIO()
        doc = SimpleDocTemplate(buf, pagesize=(595,842), rightMargin=36,leftMargin=36,topMargin=40,bottomMargin=51)
        styles = getSampleStyleSheet()
        specs = [('KickerX','EmbedSans-Bold',10,15,TEAL,17), ('TitleX','EmbedSans-Bold',31,36,BLUE,16),
                 ('SubX','EmbedSans',17,23,GRAY,28), ('BodyX','EmbedSans',10.5,16,BLUE,12),
                 ('SmallX','EmbedSans',8.5,12.5,GRAY,8), ('CellX','EmbedSans',8.5,11.5,BLUE,0),
                 ('HeadX','EmbedSans-Bold',8.5,11.5,colors.white,0)]
        for name,font,size,leading,color,after in specs:
            styles.add(ParagraphStyle(name=name,fontName=font,fontSize=size,leading=leading,textColor=color,spaceAfter=after))
        P = lambda text,sty='BodyX': Paragraph(text,styles[sty])
        c, st = self.c, self.stats
        story = [P(c['board_kicker'],'KickerX'),P(c['title_html'],'TitleX'),P(c['subtitle_html'],'SubX'),
                 P('QUESTION BOOKLET' if kind=='qp' else 'OFFICIAL MARK SCHEME EXTRACTS','KickerX')]
        card=Table([[P(f'<b>{st["questions"]}</b> unique questions'),P(f'<b>{st["marks"]}</b> full-question marks')],
                    [P(f'<b>{st["papers"]}</b> paper variants checked'),P(f'<b>{st["source_pdfs"]}</b> source PDFs archived')]],colWidths=[261.5,261.5])
        card.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),PALE),('TOPPADDING',(0,0),(-1,-1),12),
                                 ('BOTTOMPADDING',(0,0),(-1,-1),10),('LEFTPADDING',(0,0),(-1,-1),14)]))
        story += [card,Spacer(1,18),P('<font color="#008759"><b>GREEN = topic focus</b></font> | <font color="#E05709"><b>ORANGE = EXTRA</b></font><br/>'+f'{st["target_parts"]} focus parts / {st["target_marks"]} marks; {st["extra_parts"]} EXTRA parts / {st["extra_marks"]} marks. Both remain fully answerable. Colour blocks sit immediately before each original part label.'),P('<b>Coverage</b><br/>'+c['coverage_html']),
                  P(f'<b>How to use this booklet</b><br/>Work through {esc(self.rows[0]["id"])}-{esc(self.rows[-1]["id"])}. Matching IDs appear in the separate mark scheme booklet. The index gives original question and page numbers; PDF bookmarks jump directly to each question.'),
                  P('<b>Repeated papers</b><br/>Each identical question appears once here. Every original QP and MS is retained in the archive, including the duplicate variants listed in the index.')]
        if c.get('cross_topic_html'):
            story.append(P('<b>Cross-topic questions</b><br/>'+c['cross_topic_html']))
        if self.missing:
            story.append(P('<b>Missing sources</b><br/>'+esc(', '.join(m['file_name'] for m in self.missing))))
        story += [P(c['scope_html'],'SmallX'),P(c['attribution_html'],'SmallX'),PageBreak(),P('Question index','TitleX'),
                  P('Original QP/MS page numbers refer to the page labels in the downloaded PDFs. The page under each T-ID refers to this booklet.','SmallX')]
        rows = [[P(x,'HeadX') for x in ['ID / here','Source / question','Skill focus','QP pp.','MS pp.']]]
        start = count+1
        for r in self.rows:
            r['book_'+kind+'_page'] = start
            r['book_'+kind+'_pages'] = list(range(start,start+len(r['qp_pages'] if kind=='qp' else r['ms_clips'])))
            start += len(r['book_'+kind+'_pages'])
            label = self.c['sessions'][r['session']]
            src=r['sources'][0]
            qp_labels=r.get('qp_page_labels',r['qp_pages'])
            ms_labels=r.get('ms_page_labels',[v['page'] for v in r['ms_clips']])
            values=[f'<b>{esc(r["id"])}</b><br/>p. {r["book_"+kind+"_page"]}',
                    f'{esc(label)}<br/>{esc(" & ".join(r["variants"]))} / Q{esc(r["question"])} / {r["target_marks"]} target / {r["full_marks"]} full',
                    esc(r['topic_en'])+('<br/><i>Cross-topic</i>' if r.get('note') else ''),span(qp_labels),span(ms_labels)]
            rows.append([P(x,'CellX') for x in values])
        table = Table(rows,colWidths=[43,124,242,54,60],repeatRows=1)
        table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),BLUE),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#F1F6F7')]),
             ('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),
             ('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('LINEBELOW',(0,0),(-1,0),.5,BLUE)]))
        story += [table,Spacer(1,14),P(esc(c.get('duplicate_note','')),'SmallX')]
        doc.build(story,onFirstPage=self.footer,onLaterPages=self.footer)
        return fitz.open(stream=buf.getvalue(),filetype='pdf')

    def title(self,r):
        return f'{r["id"]} | {self.c["sessions"][r["session"]]} | Paper {" & ".join(r["variants"])} | Q{r["question"]}'

    def build(self, kind, dest):
        count = 2
        for _ in range(5):
            d = self.front(kind,count)
            if len(d)==count:
                break
            count=len(d); d.close()
        else:
            raise ValueError('Front matter pagination did not converge')
        toc=[[1,'Overview',1]]
        # Find the actual index opening after the cover, even if coverage prose overflowed.
        for i in range(1,len(d)):
            if d[i].get_text().startswith('Question index') or 'Question index\n' in d[i].get_text():
                toc.append([1,'Question index',i+1]); break
        for r in self.rows:
            src=r['sources'][0]; q=self.cache[src[kind]['file_name']]
            toc.append([1,self.title(r),len(d)+1])
            if kind=='qp':
                clips={x['page']:x['rect'] for x in r.get('qp_clips',[])}
                for pn in r['qp_pages']:
                    sp=q[pn-1]
                    if pn in clips:
                        rect=fitz.Rect(clips[pn])
                        if not sp.rect.contains(rect):
                            raise ValueError(f'QP clip outside original: {r["id"]}')
                        p=d.new_page(width=sp.rect.width,height=sp.rect.height)
                        p.show_pdf_page(rect,q,pn-1,clip=rect)
                    else:
                        d.insert_pdf(q,from_page=pn-1,to_page=pn-1);p=d[-1]
                    title=self.title(r)+f' | {r["marks"]} marks'
                    if pdfmetrics.stringWidth(title,'EmbedSans-Bold',8)>p.rect.width-145:
                        raise ValueError(f'QP metadata too long: {r["id"]}; shorten session label or adapt header')
                    ins(p,(29,17),title,bold=True,color=(.07,.26,.30))
                    ins(p,(p.rect.width-102,17),f'Booklet p. {len(d)}')
                    self.marker_records['qp'] += draw_scope_marks(p,sp,r,'qp',pn,
                        fitz.Rect(clips[pn]) if pn in clips else sp.rect)
            else:
                for cl in r['ms_clips']:
                    pn=cl['page'];sp=q[pn-1];sp.remove_rotation()
                    header=fitz.Rect(cl.get('header_rect',self.c['ms_header_rect']))
                    body=fitz.Rect(cl['rect'])
                    for rect in (header,body):
                        if rect.is_empty or not sp.rect.contains(rect):
                            raise ValueError(f'MS clip outside original page: {r["id"]}, page {pn}')
                    if abs(header.x0-body.x0)>1 or abs(header.width-body.width)>1:
                        raise ValueError(f'MS heading/body columns do not align: {r["id"]}')
                    width,height=self.c.get('ms_page_size',[842,595])
                    if 20+body.width>width-19 or 79+body.height>height-38:
                        raise ValueError(f'MS clip does not fit; split at a row boundary: {r["id"]}, page {pn}')
                    p=d.new_page(width=width,height=height)
                    ins(p,(25,20),self.title(r),size=13,bold=True,color=(.07,.22,.29))
                    ins(p,(25,35),r['topic_en'],size=9)
                    label=cl.get('page_label',pn)
                    marks_scope=r.get('marks_scope_label','for the complete question')
                    ins(p,(25,47),f'Official MS: {src["ms"]["file_name"]} | original page {label} | {r["marks"]} marks {marks_scope}')
                    p.show_pdf_page(fitz.Rect(20,52,20+header.width,52+header.height),q,pn-1,clip=header)
                    p.show_pdf_page(fitz.Rect(20,79,20+body.width,79+body.height),q,pn-1,clip=body)
                    self.marker_records['ms'] += draw_scope_marks(p,sp,r,'ms',pn,body,
                        offset=(20-body.x0,79-body.y0))
                    source_line=f'Source: {self.c["copyright_label"]} | original MS p. {label} | via {self.c["source_label"]}'
                    page_label=f'Booklet p. {len(d)}'
                    page_x=width-20-pdfmetrics.stringWidth(page_label,'EmbedSans',8)
                    source_size=8
                    source_width=page_x-12-25
                    while source_size>6.5 and pdfmetrics.stringWidth(source_line,'EmbedSans',source_size)>source_width:
                        source_size-=.25
                    if pdfmetrics.stringWidth(source_line,'EmbedSans',source_size)>source_width:
                        raise ValueError('MS footer source is too long; shorten source_label or reserve more page width')
                    ins(p,(25,height-13),source_line,size=source_size)
                    ins(p,(page_x,height-13),page_label)
                    url=self.files[src['ms']['file_name']].get('url')
                    if url:
                        p.insert_link({'kind':fitz.LINK_URI,'from':fitz.Rect(25,height-24,page_x-12,height-5),'uri':url})
        validate_marker_coverage(self.rows,kind,self.marker_records[kind])
        d.set_toc(toc)
        d.set_metadata({'title':f'{self.c["course_label"]} {self.c["paper_label"]} - {self.c["title_text"]} - {kind.upper()} {self.c["period"]}',
                        'author':'Topic compilation','subject':f'{self.stats["questions"]} unique questions, {self.stats["marks"]} marks'})
        dest.write_bytes(d.tobytes(garbage=4,deflate=True))
        expected=count+sum(len(r['qp_pages'] if kind=='qp' else r['ms_clips']) for r in self.rows)
        if len(d)!=expected or len(d.get_toc())!=len(self.rows)+2:
            raise ValueError('Page/bookmark count mismatch')
        pages=len(d);d.close();return pages

    def package(self, output):
        name=self.c['package_name']
        if Path(name).name!=name:
            raise ValueError('package_name must be a directory basename')
        package=output/name
        package.mkdir(parents=True,exist_ok=True)
        if any(package.iterdir()):
            raise ValueError('Output package is not empty; use a fresh output directory')
        base=self.c['book_base']+'_'+self.c['period']
        qp_name=base+'_Questions.pdf';ms_name=base+'_Mark_Schemes.pdf'
        qp_count=self.build('qp',package/qp_name);ms_count=self.build('ms',package/ms_name)
        archived=[]
        for m in self.files.values():
            rel=Path('Original_Papers')/m['session_label']/m['kind'].upper()/m['file_name']
            target=package/rel;target.parent.mkdir(parents=True,exist_ok=True)
            if not target.resolve().is_relative_to(package.resolve()):
                raise ValueError('Archive path outside package')
            shutil.copy2(self.root/m['path'],target)
            entry={k:v for k,v in m.items() if k not in ('path','front','expected_text')}
            entry['archive_path']=rel.as_posix();archived.append(entry)
            m['archive_path']=rel.as_posix()
        (package/'download_manifest.json').write_text(json.dumps({'checked_at':self.c['checked_at'],'count':len(archived),'files':archived,'missing':self.missing},ensure_ascii=False,indent=2),encoding='utf-8')
        (package/'question_index.json').write_text(json.dumps(self.rows,ensure_ascii=False,indent=2),encoding='utf-8')
        (package/'scope_markers.json').write_text(json.dumps(self.marker_records,ensure_ascii=False,indent=2),encoding='utf-8')
        self.write_html(package,qp_name,ms_name)
        (package/'README.txt').write_text(f'{self.c["html_title"]}\n打开 INDEX.html，或两份 PDF。\n完整解压后，索引内相对链接可打开 Original_Papers 中的原卷。\n检查日期：{self.c["checked_at"]}\n{self.stats["questions"]} 道不重复题；{self.stats["marks"]} 分；{len(archived)} 份原始 PDF。\n',encoding='utf-8')
        zip_path=output/(name+'_Full_Pack.zip')
        with zipfile.ZipFile(zip_path,'w',compression=zipfile.ZIP_DEFLATED) as z:
            for file in sorted(package.rglob('*')):
                if file.is_file():z.write(file,file.relative_to(output))
        report=dict(self.stats,qp_pages=qp_count,ms_pages=ms_count,package=str(package),zip=str(zip_path),missing_sources=len(self.missing))
        (output/(name+'_build_report.json')).write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
        for d in self.cache.values():d.close()
        return report

    def write_html(self,package,qp_name,ms_name):
        rows=[]
        for r in self.rows:
            for src in r['sources']:
                links=[]
                for kind in ('qp','ms'):
                    m=self.files[src[kind]['file_name']]
                    pages=src.get('qp_pages',r['qp_pages']) if kind=='qp' else src['ms_pages']
                    links.append(f'<a href="{esc(m["archive_path"])}#page={pages[0]}">{kind.upper()} pp. {span(pages)}</a>')
                rows.append(f'<tr><td><a href="{esc(qp_name)}#page={r["book_qp_page"]}">{esc(r["id"])}</a></td><td>{esc(self.c["sessions"][r["session"]])}</td><td>{esc(self.c["course_code"]+"/"+src["variant"])}</td><td>Q{esc(r["question"])}</td><td>{r["marks"]}</td><td>{esc(r["topic_zh"])}</td><td>{links[0]}</td><td>{links[1]}</td></tr>')
        css=(ASSETS/'index.css').read_text()
        notes=''.join('<li>'+esc(x)+'</li>' for x in self.c.get('html_notes',[]))
        refs='；'.join(f'<a href="{esc(x["url"])}">{esc(x["title"])}</a>' for x in self.c.get('references',[]))
        missing='<p>未获取文件：'+esc(', '.join(x['file_name'] for x in self.missing))+'</p>' if self.missing else ''
        s=self.stats
        text=f'''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(self.c['html_title'])}</title><style>{css}</style><main>
<p class="muted">{esc(self.c['course_label'])} · {esc(self.c['paper_label'])} · 截至 {esc(self.c['checked_at'])}</p><h1>{esc(self.c['html_title'])}</h1>
<div class="numbers">{s['papers']} 套试卷 · {s['questions']} 题组 · 重点 {s['target_parts']} 小题/{s['target_marks']}分 · EXTRA {s['extra_parts']} 小题/{s['extra_marks']}分 · 完整 {s['marks']}分</div>
<div class="panel"><span style="color:#008759">■ 绿色=专题重点</span>　<span style="color:#E05709">■ 橙色=EXTRA</span><p>每个原始小题题号紧前有实心色块，题号加淡色框；题干、作答空间和全部官方MS完整保留。</p></div>
<div class="panel"><b>打开练习：</b> <a href="{esc(qp_name)}">题册 PDF</a>　|　<a href="{esc(ms_name)}">配套官方 MS PDF</a><p>{esc(self.c['html_intro'])}</p>{missing}<p>题册与答案册使用相同 T 编号；点击编号跳转题册。QP/MS 链接中的数字为原 PDF 物理页码。</p></div>
<div class="panel scroll"><table><thead><tr><th>题册编号</th><th>场次</th><th>卷号</th><th>题号</th><th>分值</th><th>考点</th><th>原题</th><th>原 MS</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div>
<div class="panel"><b>重复题、交叉考点与筛选口径</b><p>{esc(self.c.get('duplicate_note',''))}</p><ul>{notes}</ul><p class="muted">原题和官方评分内容保留原始排版。原卷已有水印保留。解压完整文件夹后可使用相对链接；PDF 内部跳页取决于阅读器。</p></div>
<div class="panel"><b>来源与文件完整性</b><p>原卷版权：{esc(self.c['copyright_label'])}。本目录为独立整理。{refs}</p><p><code>download_manifest.json</code> 包含来源、页数、字节数与 SHA-256；<code>question_index.json</code> 包含题目及裁切定位。</p></div></main></html>'''
        (package/'INDEX.html').write_text(text,encoding='utf-8')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('project','selection','manifest','source-root','output'):
        parser.add_argument('--'+name,required=True,type=Path)
    args=parser.parse_args();register_fonts()
    read=lambda p:json.loads(p.read_text(encoding='utf-8'))
    manifest=read(args.manifest)
    if isinstance(manifest,dict):manifest=manifest['files']
    compiler=Compiler(read(args.project),read(args.selection),manifest,args.source_root)
    print(json.dumps(compiler.package(args.output),ensure_ascii=False))


if __name__=='__main__':main()
