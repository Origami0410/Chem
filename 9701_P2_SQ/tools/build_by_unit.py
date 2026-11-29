#!/usr/bin/env python3
"""Unit-sectioned QP / MS booklets for CAIE 9701 Paper 2, built on the compile-topic-pastpapers-marked skill.

Changes to the skill's build_booklets.py: questions are grouped into unit sections (one divider page per
unit, nested bookmarks), green/orange is relative to each section's unit, every marker carries its syllabus
code, Unit 1-8 parts needing Unit 9-22 knowledge carry a purple +U tag, and MS extracts can be scaled up
(the 2020 Feb/March MS is a shrunken landscape table) or split at row boundaries.
"""
import argparse
import collections
import copy
import hashlib
import html
import io
import json
import shutil
import sys
import zipfile
from pathlib import Path

import fitz
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / 'skill' / 'scripts'))
from build_booklets import ASSETS, BLUE, GRAY, PALE, TEAL, esc, ins, register_fonts, span  # noqa: E402
import unit_markers  # noqa: E402

SERIES = {'w': 3, 's': 2, 'm': 1}
GREEN_HEX, ORANGE_HEX, PURPLE_HEX = '#008759', '#E05709', '#6B38A8'
X0, Y_HEAD = 40, 52            # MS extract placement (left margin keeps codes outside the table)


def code_key(c):
    return [int(x) for x in c.split('.')]


class Compiler:
    def __init__(self, project, units, selection, manifest, source_root):
        self.c, self.u, self.rows = project, units, copy.deepcopy(selection)
        self.root = source_root.resolve()
        self.missing = [m for m in manifest if m.get('status', 'ok') != 'ok']
        if self.missing:
            raise ValueError('Failed sources exist')
        self.files = {m['file_name']: dict(m) for m in manifest}
        self.cache = {}
        for name, m in self.files.items():
            p = (self.root / m['path']).resolve()
            if not p.is_relative_to(self.root):
                raise ValueError(f'Source path outside root: {name}')
            data = p.read_bytes()
            digest = hashlib.sha256(data).hexdigest()
            if m.get('sha256') and m['sha256'] != digest:
                raise ValueError(f'Source checksum changed: {name}')
            m.update(bytes=len(data), sha256=digest)
            self.cache[name] = fitz.open(p)
            m['pages'] = len(self.cache[name])
        if len({r['id'] for r in self.rows}) != len(self.rows):
            raise ValueError('Duplicate ID')
        for r in self.rows:
            self.validate(r)
        self.by_unit = collections.OrderedDict()
        for r in self.rows:
            self.by_unit.setdefault(r['unit'], []).append(r)
        if list(self.by_unit) != sorted(self.by_unit):
            raise ValueError('Rows are not grouped by unit')
        parts = [(r, p) for r in self.rows for p in r['scope_parts']]
        self.stats = {'questions': len(self.rows), 'marks': sum(r['marks'] for r in self.rows),
                      'papers': sum(m['kind'] == 'qp' for m in self.files.values()), 'source_pdfs': len(self.files),
                      'occurrences': sum(len(r['sources']) for r in self.rows),
                      'target_parts': sum(p['scope'] == 'target' for _, p in parts),
                      'target_marks': sum(p['marks'] for _, p in parts if p['scope'] == 'target'),
                      'extra_parts': sum(p['scope'] == 'extra' for _, p in parts),
                      'extra_marks': sum(p['marks'] for _, p in parts if p['scope'] == 'extra'),
                      'flag_parts': sum(bool(p['flag_units']) for _, p in parts)}
        self.marker_records = {'qp': [], 'ms': []}

    # ---------- checks ----------
    def validate(self, r):
        parts = r['scope_parts']
        if len({p['label'] for p in parts}) != len(parts):
            raise ValueError(f'{r["id"]}: duplicate part label')
        if abs(sum(p['marks'] for p in parts) - r['marks']) > .001:
            raise ValueError(f'{r["id"]}: part marks must add up to the full question')
        for p in parts:
            if p['scope'] != ('target' if p['unit'] == r['unit'] else 'extra'):
                raise ValueError(f'{r["id"]}/{p["label"]}: scope does not match section unit')
            if p['code'] not in self.u[str(p['unit'])]['subsections']:
                raise ValueError(f'{r["id"]}/{p["label"]}: unknown code {p["code"]}')
            if p['flag_units'] and (p['unit'] > 8 or min(p['flag_units']) < 9):
                raise ValueError(f'{r["id"]}/{p["label"]}: cross-block flag only for Unit 1-8 parts needing 9-22')
            if not p['qp_anchors'] or (not r.get('ms_missing') and not p['ms_anchors']):
                raise ValueError(f'{r["id"]}/{p["label"]}: missing label anchor')
        r['target_marks'] = sum(p['marks'] for p in parts if p['scope'] == 'target')
        r['extra_marks'] = r['marks'] - r['target_marks']
        if r['target_marks'] != r['unit_marks']:
            raise ValueError(f'{r["id"]}: unit share mismatch')
        for src in r['sources']:
            for kind in ('qp', 'ms'):
                m = self.files[src[kind]['file_name']]
                if m['kind'] != kind or m['variant'] != src['variant'] or m['session'] != r['session']:
                    raise ValueError(f'QP/MS identity mismatch: {r["id"]}')
            if any(p < 1 or p > self.files[src['qp']['file_name']]['pages'] for p in r['qp_pages']):
                raise ValueError(f'Invalid QP page: {r["id"]}')
        if not r.get('ms_missing') and {c['page'] for c in r['ms_clips']} != set(r['sources'][0]['ms_pages']):
            raise ValueError(f'MS crop pages differ from the source index: {r["id"]}')

    # ---------- text helpers ----------
    def title(self, r):
        return f'{r["id"]} | {self.c["sessions"][r["session"]]} | Paper {" & ".join(r["variants"])} | Q{r["question"]}'

    def unit_name(self, u):
        return self.u[str(u)]['en']

    def codes_html(self, r, size=7.5):
        codes = ' '.join(r['codes'])
        out = f'<font size="{size}" color="{GREEN_HEX}">{esc(codes)}</font>'
        if r['flag_units']:
            out += f' <font size="{size}" color="{PURPLE_HEX}"><b>{esc(" ".join("+U%d" % u for u in r["flag_units"]))}</b></font>'
        return out

    # ---------- page plan ----------
    def body_plan(self, kind):
        """List of ('divider', unit) / ('row', row, n_pages) in booklet order."""
        plan = []
        for unit, rows in self.by_unit.items():
            plan.append(('divider', unit, 1))
            for r in rows:
                n = len(r['qp_pages']) if kind == 'qp' else (len(self.ms_pieces(r)) if not r.get('ms_missing') else 1)
                plan.append(('row', r, n))
        return plan

    def ms_pieces(self, r):
        if '_pieces' in r:
            return r['_pieces']
        pieces = []
        width = max(c['rect'][2] - c['rect'][0] for c in r['ms_clips'])
        base = min(1.0, (842 - X0 - 22) / width) if width > 650 else (842 - X0 - 22) / width
        for cl in r['ms_clips']:
            header = fitz.Rect(cl['header_rect'])
            body = fitz.Rect(cl['rect'])
            rows = [y for y in cl['rows'] if body.y0 + 2 < y < body.y1 - 2]
            y0 = body.y0
            while True:
                avail = 595 - 38 - (Y_HEAD + header.height * base)
                if (body.y1 - y0) * base <= avail:
                    pieces.append((cl, fitz.Rect(body.x0, y0, body.x1, body.y1), base))
                    break
                cuts = [y for y in rows if y > y0 + 5 and (y - y0) * base <= avail]
                if cuts:
                    pieces.append((cl, fitz.Rect(body.x0, y0, body.x1, cuts[-1] + .9), base))
                    y0 = cuts[-1] - .8
                    continue
                nxt = [y for y in rows if y > y0 + 5]
                end = nxt[0] + .9 if nxt else body.y1
                s = avail / (end - y0)
                if s < (1.0 if base > 1 else .85 * base):
                    raise ValueError(f'MS row too tall to fit legibly: {r["id"]} page {cl["page"]}')
                pieces.append((cl, fitz.Rect(body.x0, y0, body.x1, end), s))
                if end >= body.y1 - .1:
                    break
                y0 = end - 1.7
        r['_pieces'] = pieces
        return pieces

    # ---------- front matter ----------
    def styles(self):
        styles = getSampleStyleSheet()
        specs = [('KickerX', 'EmbedSans-Bold', 10, 15, TEAL, 17), ('TitleX', 'EmbedSans-Bold', 31, 36, BLUE, 16),
                 ('SubX', 'EmbedSans', 17, 23, GRAY, 28), ('BodyX', 'EmbedSans', 10.5, 16, BLUE, 12),
                 ('SmallX', 'EmbedSans', 8.5, 12.5, GRAY, 8), ('CellX', 'EmbedSans', 8.5, 11.5, BLUE, 0),
                 ('HeadX', 'EmbedSans-Bold', 8.5, 11.5, colors.white, 0), ('UnitX', 'EmbedSans-Bold', 9.5, 12.5, BLUE, 0),
                 ('H2X', 'EmbedSans-Bold', 22, 27, BLUE, 10)]
        for name, font, size, leading, color, after in specs:
            styles.add(ParagraphStyle(name=name, fontName=font, fontSize=size, leading=leading, textColor=color, spaceAfter=after))
        return styles

    def footer(self, c, doc):
        c.setStrokeColor(colors.HexColor('#DAE4E7'))
        c.line(36, 40, 559, 40)
        c.setFont('EmbedSans', 8)
        c.setFillColor(GRAY)
        c.drawString(36, 26, f'{self.c["course_label"]} | {self.c["paper_label"]} | {self.c["unit_label"]} | Checked {self.c["checked_label"]}')
        c.drawRightString(559, 26, str(doc.page))

    def front(self, kind, count):
        buf = io.BytesIO()
        doc = SimpleDocTemplate(buf, pagesize=(595, 842), rightMargin=36, leftMargin=36, topMargin=40, bottomMargin=51)
        st = self.styles()
        P = lambda text, sty='BodyX': Paragraph(text, st[sty])
        c, s = self.c, self.stats
        story = [P(c['board_kicker'], 'KickerX'), P(c['title_html'], 'TitleX'), P(c['subtitle_html'], 'SubX'),
                 P('QUESTION BOOKLET' if kind == 'qp' else 'OFFICIAL MARK SCHEME EXTRACTS', 'KickerX')]
        card = Table([[P(f'<b>{s["questions"]}</b> unique questions in {len(self.by_unit)} unit sections'), P(f'<b>{s["marks"]:,}</b> full-question marks')],
                      [P(f'<b>{s["papers"]}</b> paper variants checked'), P(f'<b>{s["source_pdfs"]}</b> source PDFs archived')]], colWidths=[261.5, 261.5])
        card.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), PALE), ('TOPPADDING', (0, 0), (-1, -1), 12),
                                  ('BOTTOMPADDING', (0, 0), (-1, -1), 10), ('LEFTPADDING', (0, 0), (-1, -1), 14)]))
        story += [card, Spacer(1, 18),
                  P(f'<font color="{GREEN_HEX}"><b>GREEN = this section\'s unit</b></font> | <font color="{ORANGE_HEX}"><b>ORANGE = another unit</b></font> | '
                    f'<font color="{PURPLE_HEX}"><b>PURPLE +U10 = needs a later unit</b></font><br/>'
                    f'{s["target_parts"]} focus parts / {s["target_marks"]:,} marks; {s["extra_parts"]} other-unit parts / {s["extra_marks"]:,} marks. '
                    'Every part remains fully answerable. A colour block sits immediately before each original part label; the small code beside it is the syllabus subsection (e.g. 5.2). '
                    f'A purple tag such as +U10 marks a Unit 1-8 part that cannot be answered without knowledge from Units 9-22 ({s["flag_parts"]} parts). Units 1-8 count as one block, so a Unit 5 part using Unit 7 is not tagged.'),
                  P('<b>Coverage</b><br/>' + c['coverage_html']),
                  P('<b>How to use this booklet</b><br/>Each unit section opens with a divider page; IDs such as U05-03 match the mark scheme booklet. '
                    'Within a unit, questions run from the highest share of unit marks to the lowest, then newest session first. Bookmarks are nested by unit.'),
                  P('<b>Repeated papers</b><br/>Oct/Nov Papers 21 and 23 are identical in 2020-2025 (checked question by question); each shared question appears once with both variants listed. Every original QP and MS is archived.'),
                  P('<b>Gaps and withdrawn parts</b><br/>The published mark scheme for 9701/22 May/June 2024 stops at Question 4, so ' + ', '.join(f'{r["id"]} (Q{r["question"]})' for r in self.rows if r.get('ms_missing')) + ' has no official MS extract. '
                    'Oct/Nov 2025 Papers 21/23 and 22 Q1(c)(iii) were withdrawn by Cambridge (MS: N/A); they are kept as printed.'),
                  PageBreak(),
                  P('Units at a glance', 'TitleX'),
                  P('Questions are counted once, in their main unit. "Elsewhere" counts parts of the unit that sit (orange) in other sections.', 'SmallX')]
        elsewhere = collections.Counter()
        for r in self.rows:
            for p in r['scope_parts']:
                if p['scope'] == 'extra':
                    elsewhere[p['unit']] += p['marks']
        pages = self.page_map(kind, count)
        head = [P(x, 'HeadX') for x in ['Unit', 'Name', 'Questions', 'Unit marks / full', 'Elsewhere', 'Booklet p.']]
        trows = [head]
        for unit, rows in self.by_unit.items():
            trows.append([P(f'<b>{unit}</b>', 'CellX'), P(esc(self.unit_name(unit)), 'CellX'), P(str(len(rows)), 'CellX'),
                          P(f'{sum(r["target_marks"] for r in rows)} / {sum(r["marks"] for r in rows)}', 'CellX'),
                          P(f'{elsewhere[unit]} marks', 'CellX'), P(str(pages[('divider', unit)]), 'CellX')])
        t = Table(trows, colWidths=[36, 196, 66, 88, 70, 67], repeatRows=1)
        t.setStyle(self.table_style())
        story += [t, Spacer(1, 14), P(c['scope_html'], 'SmallX'), P(c['attribution_html'], 'SmallX'), PageBreak(), P('Question index', 'TitleX'),
                  P('Original QP/MS page numbers are physical pages of the downloaded PDFs. The page under each ID refers to this booklet. Codes are the unit subsections assessed; purple tags show later-unit knowledge needed.', 'SmallX')]
        trows = [[P(x, 'HeadX') for x in ['ID / here', 'Source / question', 'Skill focus', 'QP pp.', 'MS pp.']]]
        unit_rows = []
        for unit, rows in self.by_unit.items():
            unit_rows.append(len(trows))
            trows.append([P(f'Unit {unit} | {esc(self.unit_name(unit))} | {len(rows)} question{"s" if len(rows) != 1 else ""} | from p. {pages[("divider", unit)]}', 'UnitX'), '', '', '', ''])
            for r in rows:
                ms_labels = sorted({cl['page'] for cl in r['ms_clips']})
                values = [f'<b>{esc(r["id"])}</b><br/>p. {pages[("row", r["id"])]}',
                          f'{esc(c["sessions"][r["session"]])}<br/>{esc(" & ".join(r["variants"]))} / Q{r["question"]}<br/>{r["target_marks"]}/{r["marks"]} unit ({r["share"] * 100:.1f}%)',
                          esc(r['topic_en']) + '<br/>' + self.codes_html(r), span(r['qp_pages']), span(ms_labels) if ms_labels else 'no MS']
                trows.append([P(v, 'CellX') for v in values])
        t = Table(trows, colWidths=[52, 122, 235, 54, 60], repeatRows=1)
        style = self.table_style()
        for i in unit_rows:
            style.add('SPAN', (0, i), (-1, i))
            style.add('BACKGROUND', (0, i), (-1, i), PALE)
        t.setStyle(style)
        story.append(t)
        doc.build(story, onFirstPage=self.footer, onLaterPages=self.footer)
        return fitz.open(stream=buf.getvalue(), filetype='pdf')

    def table_style(self):
        return TableStyle([('BACKGROUND', (0, 0), (-1, 0), BLUE), ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F1F6F7')]),
                           ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('TOPPADDING', (0, 0), (-1, -1), 7), ('BOTTOMPADDING', (0, 0), (-1, -1), 7),
                           ('LEFTPADDING', (0, 0), (-1, -1), 6), ('RIGHTPADDING', (0, 0), (-1, -1), 6), ('LINEBELOW', (0, 0), (-1, 0), .5, BLUE)])

    def page_map(self, kind, count):
        pages, cur = {}, count + 1
        for item in self.body_plan(kind):
            if item[0] == 'divider':
                pages[('divider', item[1])] = cur
            else:
                pages[('row', item[1]['id'])] = cur
                item[1]['book_' + kind + '_page'] = cur
            cur += item[2]
        return pages

    def dividers(self, kind):
        size = (595, 842) if kind == 'qp' else (842, 595)
        buf = io.BytesIO()
        doc = SimpleDocTemplate(buf, pagesize=size, rightMargin=48, leftMargin=48, topMargin=70, bottomMargin=51)
        st = self.styles()
        P = lambda text, sty='BodyX': Paragraph(text, st[sty])
        elsewhere = collections.defaultdict(lambda: [0, 0])
        for r in self.rows:
            for p in r['scope_parts']:
                if p['scope'] == 'extra':
                    elsewhere[p['unit']][0] += 1
                    elsewhere[p['unit']][1] += p['marks']
        story = []
        for unit, rows in self.by_unit.items():
            subs = self.u[str(unit)]['subsections']
            code_marks = collections.Counter(p['code'] for r in rows for p in r['scope_parts'] if p['scope'] == 'target' for _ in range(p['marks']))
            lines = '<br/>'.join(f'<b>{c}</b>  {esc(v["en"])}  <font color="{GREEN_HEX}">({code_marks[c]} marks here)</font>' for c, v in subs.items())
            story += [P('QUESTION BOOKLET' if kind == 'qp' else 'OFFICIAL MARK SCHEME EXTRACTS', 'KickerX'), P(f'Unit {unit}', 'TitleX'),
                      P(esc(self.unit_name(unit)), 'SubX'),
                      P(f'<b>{len(rows)}</b> question{"s" if len(rows) != 1 else ""} ({rows[0]["id"]}-{rows[-1]["id"]}) | <b>{sum(r["target_marks"] for r in rows)}</b> unit marks out of {sum(r["marks"] for r in rows)} full-question marks'),
                      P('<b>Syllabus subsections</b><br/>' + lines),
                      P(f'Order: unit share of marks (high to low), then newest session. Parts from other units are <font color="{ORANGE_HEX}"><b>orange</b></font>; '
                        f'{elsewhere[unit][0]} further parts ({elsewhere[unit][1]} marks) of Unit {unit} sit, in orange, in other sections.'),
                      PageBreak()]
        doc.build(story[:-1])
        d = fitz.open(stream=buf.getvalue(), filetype='pdf')
        if len(d) != len(self.by_unit):
            raise ValueError('Each unit divider must fit on one page')
        return d

    # ---------- body ----------
    def build(self, kind, dest):
        count = 2
        for _ in range(6):
            d = self.front(kind, count)
            if len(d) == count:
                break
            count = len(d)
            d.close()
        else:
            raise ValueError('Front matter pagination did not converge')
        toc = [[1, 'Overview', 1]]
        for i in range(1, len(d)):
            t = d[i].get_text()
            if ('Units at a glance\n' in t or t.startswith('Units at a glance')) and not any(x[1] == 'Units at a glance' for x in toc):
                toc.append([1, 'Units at a glance', i + 1])
            if (t.startswith('Question index') or 'Question index\n' in t) and not any(x[1] == 'Question index' for x in toc):
                toc.append([1, 'Question index', i + 1])
        divs = self.dividers(kind)
        unit_index = {u: i for i, u in enumerate(self.by_unit)}
        for item in self.body_plan(kind):
            if item[0] == 'divider':
                unit = item[1]
                d.insert_pdf(divs, from_page=unit_index[unit], to_page=unit_index[unit])
                p = d[-1]
                ins(p, (p.rect.width - 20 - pdfmetrics.stringWidth(f'Booklet p. {len(d)}', 'EmbedSans', 8), p.rect.height - 26), f'Booklet p. {len(d)}')
                toc.append([1, f'Unit {unit} {self.unit_name(unit)}', len(d)])
                continue
            r = item[1]
            if len(d) + 1 != r['book_' + kind + '_page']:
                raise ValueError(f'Page plan drift at {r["id"]}')
            toc.append([2, self.title(r), len(d) + 1])
            src = r['sources'][0]
            q = self.cache[src[kind]['file_name']]
            if kind == 'qp':
                for pn in r['qp_pages']:
                    sp = q[pn - 1]
                    d.insert_pdf(q, from_page=pn - 1, to_page=pn - 1)
                    p = d[-1]
                    title = self.title(r) + f' | {r["marks"]} marks'
                    if pdfmetrics.stringWidth(title, 'EmbedSans-Bold', 8) > p.rect.width - 145:
                        raise ValueError(f'QP metadata too long: {r["id"]}')
                    ins(p, (29, 17), title, bold=True, color=(.07, .26, .30))
                    right = f'Unit {r["unit"]} | Booklet p. {len(d)}'
                    ins(p, (p.rect.width - 22 - pdfmetrics.stringWidth(right, 'EmbedSans', 8), 17), right)
                    self.marker_records['qp'] += unit_markers.draw(p, sp, r, 'qp', pn, sp.rect)
            elif r.get('ms_missing'):
                p = d.new_page(width=842, height=595)
                ins(p, (25, 20), self.title(r), size=13, bold=True, color=(.07, .22, .29))
                ins(p, (25, 35), r['topic_en'], size=9)
                ins(p, (25, 70), 'No official mark scheme extract is available for this question.', size=11, bold=True, color=(.88, .34, .035))
                for i, line in enumerate(['The mark scheme published by Cambridge for 9701/22 May/June 2024 has 13 pages and ends at Question 4(e)(ii).',
                                          'The same 13-page file was found on PapaCambridge and on two independent mirrors (checked 29 November 2026).',
                                          'The question is kept in the question booklet with its markers; use it for practice without an official MS.']):
                    ins(p, (25, 95 + 15 * i), line, size=9)
                ins(p, (842 - 20 - pdfmetrics.stringWidth(f'Booklet p. {len(d)}', 'EmbedSans', 8), 582), f'Booklet p. {len(d)}')
            else:
                for cl, body, s in self.ms_pieces(r):
                    pn = cl['page']
                    sp = q[pn - 1]
                    sp.remove_rotation()
                    header = fitz.Rect(cl['header_rect'])
                    for rect in (header, body):
                        if rect.is_empty or not sp.rect.contains(rect):
                            raise ValueError(f'MS clip outside original page: {r["id"]}, page {pn}')
                    if abs(header.x0 - body.x0) > 1 or abs(header.width - body.width) > 1:
                        raise ValueError(f'MS heading/body columns do not align: {r["id"]}')
                    p = d.new_page(width=842, height=595)
                    ins(p, (25, 20), self.title(r), size=13, bold=True, color=(.07, .22, .29))
                    ins(p, (25, 35), r['topic_en'] + f'  |  Unit {r["unit"]}: {r["target_marks"]}/{r["marks"]} marks', size=9)
                    files = ' = '.join(x['ms']['file_name'] for x in r['sources'])
                    ins(p, (25, 47), f'Official MS: {files} | original page {pn} | {r["marks"]} marks for the complete question')
                    hh = header.height * s
                    p.show_pdf_page(fitz.Rect(X0, Y_HEAD, X0 + header.width * s, Y_HEAD + hh), q, pn - 1, clip=header)
                    top = Y_HEAD + hh
                    out = fitz.Rect(X0, top, X0 + body.width * s, top + body.height * s)
                    if out.x1 > 842 - 18 or out.y1 > 595 - 36:
                        raise ValueError(f'MS clip does not fit: {r["id"]} page {pn}')
                    p.show_pdf_page(out, q, pn - 1, clip=body)
                    self.marker_records['ms'] += unit_markers.draw(p, sp, r, 'ms', pn, body, tf=(s, X0, top, body.x0, body.y0), margin_x=X0 - 2.5)
                    line = f'Source: {self.c["copyright_label"]} | original MS p. {pn} | via {self.c["source_label"]}'
                    label = f'Booklet p. {len(d)}'
                    px = 842 - 20 - pdfmetrics.stringWidth(label, 'EmbedSans', 8)
                    ins(p, (25, 582), line, size=7.5)
                    ins(p, (px, 582), label)
                    url = self.files[src['ms']['file_name']].get('url')
                    if url:
                        p.insert_link({'kind': fitz.LINK_URI, 'from': fitz.Rect(25, 571, px - 12, 590), 'uri': url})
        rows_with = [r for r in self.rows if not (kind == 'ms' and r.get('ms_missing'))]
        unit_markers.validate_coverage(rows_with, kind, self.marker_records[kind])
        d.set_toc(toc)
        d.set_metadata({'title': f'{self.c["course_label"]} {self.c["paper_label"]} - {self.c["title_text"]} - {kind.upper()} {self.c["period"]}',
                        'author': 'Topic compilation', 'subject': f'{self.stats["questions"]} unique questions, {self.stats["marks"]} marks'})
        d.subset_fonts()
        dest.write_bytes(d.tobytes(garbage=4, deflate=True))
        expected = count + sum(item[2] for item in self.body_plan(kind))
        if len(d) != expected or len(d.get_toc()) != len(toc):
            raise ValueError('Page/bookmark count mismatch')
        n = len(d)
        d.close()
        return n

    # ---------- package ----------
    def package(self, output):
        name = self.c['package_name']
        package = output / name
        package.mkdir(parents=True, exist_ok=True)
        if any(package.iterdir()):
            raise ValueError('Output package is not empty; use a fresh output directory')
        base = self.c['book_base'] + '_' + self.c['period']
        qp_name, ms_name = base + '_Questions.pdf', base + '_Mark_Schemes.pdf'
        qp_count = self.build('qp', package / qp_name)
        ms_count = self.build('ms', package / ms_name)
        archived = []
        for m in self.files.values():
            rel = Path('Original_Papers') / m['session_label'] / m['kind'].upper() / m['file_name']
            target = package / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(self.root / m['path'], target)
            entry = {k: v for k, v in m.items() if k not in ('path', 'expected_text')}
            entry['archive_path'] = rel.as_posix()
            archived.append(entry)
            m['archive_path'] = rel.as_posix()
        (package / 'download_manifest.json').write_text(json.dumps({'checked_at': self.c['checked_at'], 'count': len(archived), 'files': archived, 'missing': []}, ensure_ascii=False, indent=2), encoding='utf-8')
        clean = [{k: v for k, v in r.items() if not k.startswith('_')} for r in self.rows]
        (package / 'question_index.json').write_text(json.dumps(clean, ensure_ascii=False, indent=1), encoding='utf-8')
        (package / 'scope_markers.json').write_text(json.dumps(self.marker_records, ensure_ascii=False, indent=1), encoding='utf-8')
        self.write_html(package, qp_name, ms_name)
        s = self.stats
        (package / 'README.txt').write_text(f'{self.c["html_title"]}\n打开 INDEX.html，或两份 PDF。\n完整解压后，索引内相对链接可打开 Original_Papers 中的原卷。\n检查日期：{self.c["checked_at"]}\n'
                                            f'{s["questions"]} 道不重复题，分 {len(self.by_unit)} 个单元；完整 {s["marks"]} 分；{len(archived)} 份原始 PDF。\n', encoding='utf-8')
        zip_path = output / (name + '_Full_Pack.zip')
        with zipfile.ZipFile(zip_path, 'w', compression=zipfile.ZIP_DEFLATED) as z:
            for file in sorted(package.rglob('*')):
                if file.is_file():
                    z.write(file, file.relative_to(output))
        report = dict(s, qp_pages=qp_count, ms_pages=ms_count, package=str(package), zip=str(zip_path),
                      tags_not_left={k: collections.Counter(m['tag'] for m in v if m['tag'] != 'left') for k, v in self.marker_records.items()})
        (output / (name + '_build_report.json')).write_text(json.dumps(report, ensure_ascii=False, indent=2, default=dict), encoding='utf-8')
        for d in self.cache.values():
            d.close()
        return report

    def write_html(self, package, qp_name, ms_name):
        body = []
        for unit, rows in self.by_unit.items():
            uz = self.u[str(unit)]
            body.append(f'<tr class="unit"><td colspan="8">第 {unit} 单元 · {esc(uz["zh"])}（{esc(uz["en"])}）· {len(rows)} 题 · '
                        f'<a href="{esc(qp_name)}#page={rows[0]["book_qp_page"] - 1}">题册</a> · <a href="{esc(ms_name)}#page={rows[0]["book_ms_page"] - 1}">MS</a></td></tr>')
            for r in rows:
                links = []
                for src in r['sources']:
                    q = self.files[src['qp']['file_name']]
                    m = self.files[src['ms']['file_name']]
                    l = f'<a href="{esc(q["archive_path"])}#page={r["qp_pages"][0]}">QP {src["variant"]}</a>'
                    l += f' / <a href="{esc(m["archive_path"])}#page={src["ms_pages"][0]}">MS</a>' if src['ms_pages'] else ' / 无官方 MS'
                    links.append(l)
                zh = '；'.join(f'{c} {self.u[c.split(".")[0]]["subsections"][c]["zh"]}' for c in r['codes'])
                flags = ''.join(f' <span class="flag">+U{u}</span>' for u in r['flag_units'])
                body.append(f'<tr><td><a href="{esc(qp_name)}#page={r["book_qp_page"]}">{esc(r["id"])}</a></td><td>{esc(self.c["sessions"][r["session"]])}</td>'
                            f'<td>{esc(" & ".join(r["variants"]))} / Q{r["question"]}</td><td>{r["target_marks"]}/{r["marks"]}（{r["share"] * 100:.0f}%）</td>'
                            f'<td>{esc(zh)}{flags}</td><td>{esc(r["topic_en"])}</td><td>{"<br>".join(links)}</td>'
                            f'<td><a href="{esc(ms_name)}#page={r["book_ms_page"]}">MS 册</a></td></tr>')
        css = (ASSETS / 'index.css').read_text() + '.unit td{background:#eaf4f2;font-weight:700;color:#13384a}.flag{color:#6b38a8;font-weight:700}'
        refs = '；'.join(f'<a href="{esc(x["url"])}">{esc(x["title"])}</a>' for x in self.c.get('references', []))
        s = self.stats
        text = f'''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(self.c['html_title'])}</title><style>{css}</style><main>
<p class="muted">{esc(self.c['course_label'])} · {esc(self.c['paper_label'])} · 截至 {esc(self.c['checked_at'])}</p><h1>{esc(self.c['html_title'])}</h1>
<div class="numbers">{s['papers']} 套试卷 · {s['questions']} 题组 · {len(self.by_unit)} 个单元 · 本单元重点 {s['target_parts']} 小题/{s['target_marks']}分 · 其他单元(EXTRA) {s['extra_parts']} 小题/{s['extra_marks']}分 · 完整 {s['marks']}分</div>
<div class="panel"><span style="color:#008759">■ 绿色=所在单元的小题</span>　<span style="color:#E05709">■ 橙色=其他单元的小题</span>　<span class="flag">+U10 紫色=第1–8单元的小题需要用到第9–22单元知识（共 {s['flag_parts']} 个小题）</span>
<p>每个原始小题题号紧前有实心色块，题号加淡色框，色块旁的小字是考纲小节编号（如 5.2）。第1–8单元视为一个整体、其余单元视为另一个整体：只有前一整体的小题用到后一整体的知识才加紫色标记。题干、作答空间和全部官方 MS 完整保留。</p></div>
<div class="panel"><b>打开练习：</b> <a href="{esc(qp_name)}">题册 PDF</a>　|　<a href="{esc(ms_name)}">配套官方 MS PDF</a>
<p>每道题只出现一次，归入其分值占比最高的单元（并列取单元号小者）。单元内按该单元分值占比从高到低排列，再按场次从新到旧、卷号、题号。题册与 MS 册使用相同编号（如 U05-03）。</p>
<p>缺口：2024 May/June 9701/22 的官方 MS 只到第 4 题，第 5 题无官方评分（PapaCambridge 及两个镜像均如此）。2025 Oct/Nov 21/23 与 22 的 Q1(c)(iii) 被考试局取消（MS 为 N/A），按原样保留。</p></div>
<div class="panel scroll"><table><thead><tr><th>编号</th><th>场次</th><th>卷/题</th><th>本单元分值</th><th>考点（考纲小节）</th><th>英文考点</th><th>原卷</th><th>MS</th></tr></thead><tbody>{''.join(body)}</tbody></table></div>
<div class="panel"><b>重复题与筛选口径</b><p>2020–2025 年 Oct/Nov 的 21 与 23 卷逐题核对完全相同，只收一次，两份原卷都归档。考纲编号按 2025–2027 考纲（与 2022–2024 的 AS 编号相同）；2020–2021 年试卷按内容映射到现行单元。按小节编号的分类是独立整理，不代表考试局官方分类。</p></div>
<div class="panel"><b>来源与文件完整性</b><p>原卷版权：{esc(self.c['copyright_label'])}。本目录为独立整理。{refs}</p><p><code>download_manifest.json</code> 记录来源、页数、字节数与 SHA-256；<code>question_index.json</code> 含逐小题考点与坐标；<code>scope_markers.json</code> 记录每个彩标在册中的位置。</p></div></main></html>'''
        (package / 'INDEX.html').write_text(text, encoding='utf-8')


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for name in ('project', 'units', 'selection', 'manifest', 'source-root', 'output'):
        ap.add_argument('--' + name, required=True, type=Path)
    a = ap.parse_args()
    register_fonts()
    read = lambda p: json.loads(p.read_text(encoding='utf-8'))
    manifest = read(a.manifest)
    if isinstance(manifest, dict):
        manifest = manifest['files']
    comp = Compiler(read(a.project), read(a.units), read(a.selection), manifest, a.source_root)
    print(json.dumps(comp.package(a.output), ensure_ascii=False, default=dict))


if __name__ == '__main__':
    main()
