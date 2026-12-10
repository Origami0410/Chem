"""Build 9231 FP1 mock papers (question papers + mark schemes) from the topical PDF."""
import io, sys, re, logging, json
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Table, TableStyle, SimpleDocTemplate, Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm

logging.disable(logging.CRITICAL)
SRC = sys.argv[1]
OUT = sys.argv[2]

pdfmetrics.registerFont(TTFont('DV', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('DVB', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
pdfmetrics.registerFont(TTFont('ZH', '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc', subfontIndex=0))

TEAL = colors.HexColor('#117b83')
NAVY = colors.HexColor('#142c46')


def mix(s, bold=False):
    """Wrap CJK runs in the CJK font, everything else in DejaVu (keeps Greek/maths glyphs)."""
    out = []
    for run in re.findall(r'[　-鿿＀-￯]+|[^　-鿿＀-￯]+', s):
        if re.match(r'[　-鿿＀-￯]', run):
            out.append(f'<font name="ZH">{run}</font>')
        else:
            out.append(f'<font name="{"DVB" if bold else "DV"}">{run}</font>')
    return ''.join(out)


# ---------------------------------------------------------------- selection
# qp / ms = page numbers (1-based) in the topical collection PDF
MOCKS = [
    dict(n=1, title='Mock 1', blurb='全部选自 2026 夏季卷（最新一季）', qs=[
        dict(src='2026 Summer · Paper 13 · Q1', unit='1 Roots of polynomial equations', marks=7, qp=[30, 31], ms=[943],
             kp='由 Σα、Σα²、Σα⁻¹ 反求系数 b, c, d；再求 Σα³', rev='复习卷 Q1(a)、Q8(a)'),
        dict(src='2026 Summer · Paper 13 · Q2', unit='4 Matrices', marks=9, qp=[251, 252], ms=[944],
             kp='矩阵乘积 → 两步变换（类型与先后顺序）；过原点的不变直线', rev='复习卷 Q3(a)(b)'),
        dict(src='2026 Summer · Paper 11/12 · Q5', unit='6 Vectors', marks=11, qp=[411, 412], ms=[926, 927, 928],
             kp='异面直线最短距离；含一条直线和一个点的平面（叉乘求法向量）；两平面夹角', rev='复习卷 Q5(a)(c)'),
        dict(src='2026 Summer · Paper 14 · Q6', unit='2 Rational functions', marks=13, qp=[145, 146], ms=[973, 974, 975, 976],
             kp='渐近线、驻点、草图；画 y = 1/f(x) 并解 1/f(x) < f(x)', rev='复习卷 Q6(b)(c)'),
    ]),
    dict(n=2, title='Mock 2', blurb='2026 夏季 + 2025 夏/冬季', qs=[
        dict(src='2026 Summer · Paper 14 · Q2', unit='1 Roots of polynomial equations', marks=7, qp=[58], ms=[965, 966],
             kp='倒数型换元 y = 1/x³ 求新方程；新根的平方和', rev='复习卷 Q1(a)(b)'),
        dict(src='2026 Summer · Paper 11/12 · Q3', unit='4 Matrices', marks=9, qp=[249, 250], ms=[922, 923],
             kp='"先伸缩后错切"的复合矩阵（乘法顺序）；不变点直线；面积比 = |det| → k 的两个值（含定向）', rev='复习卷 Q3(a)(c)、Q13(a)'),
        dict(src='2025 Summer · Paper 13 · Q5', unit='6 Vectors', marks=11, qp=[393, 394], ms=[831, 832],
             kp='平面化为 Cartesian 方程；点到平面的垂足；直线与平面的夹角', rev='复习卷 Q10(a)(b)、Q5(a)'),
        dict(src='2025 Winter · Paper 11/13 · Q7', unit='2 Rational functions', marks=14, qp=[130, 131, 132], ms=[870, 871, 872],
             kp='渐近线、无驻点证明、带截距草图；|f(x)| 的图像；解 |f(x)| > 2', rev='复习卷 Q9(a)(c)'),
    ]),
    dict(n=3, title='Mock 3', blurb='2025 夏/冬季 + 2024 冬季', qs=[
        dict(src='2025 Winter · Paper 12 · Q2', unit='1 Roots of polynomial equations', marks=8, qp=[63, 64], ms=[882],
             kp='由 Σα、Σα²、Σα⁴ 反求系数（幂和递推）', rev='复习卷 Q8(a)、Q1(a)'),
        dict(src='2025 Summer · Paper 13 · Q1', unit='4 Matrices', marks=11, qp=[265, 266], ms=[827, 828],
             kp='"先伸缩后旋转"的复合矩阵；不变直线；把像变回原图的逆矩阵', rev='复习卷 Q3(a)(b)、Q13(b)'),
        dict(src='2024 Winter · Paper 12 · Q2', unit='6 Vectors', marks=7, qp=[383, 384], ms=[790],
             kp='含一条直线且平行于给定向量的平面（叉乘 → Cartesian）；直线与平面夹角', rev='复习卷 Q5(a)'),
        dict(src='2025 Summer · Paper 13 · Q6', unit='2 Rational functions', marks=14, qp=[125, 126, 127], ms=[832, 833, 834],
             kp='含参数 a 的渐近线与驻点；|f(x)| 的图像；|f(x)| = a 恰有两个解时 a 的范围', rev='复习卷 Q9(a)(b)、Q6(a)'),
    ]),
]


def overlay(width, height, box, text, sub=None):
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=(width, height))
    x0, y0, x1, y1 = box
    c.setFillColor(colors.white)
    c.setStrokeColor(colors.white)
    c.rect(x0, y0, x1 - x0, y1 - y0, fill=1, stroke=0)
    c.setFillColor(TEAL)
    c.setFont('DVB', 9.5)
    c.drawString(x0 + 4, y0 + (y1 - y0) / 2 - 3.2 + (4 if sub else 0), text)
    if sub:
        c.setFont('DV', 7.5)
        c.setFillColor(colors.HexColor('#555555'))
        c.drawString(x0 + 4, y0 + (y1 - y0) / 2 - 8, sub)
    c.save()
    buf.seek(0)
    return PdfReader(buf).pages[0]


def nav_box(page):
    """Rectangle covering the navigation-link rows at the top of a collection page."""
    rects = [[float(v) for v in a.get_object()['/Rect']] for a in (page.get('/Annots') or [])]
    top = [r for r in rects if r[3] > float(page.mediabox[3]) - 80]
    if not top:
        return None
    return (12, min(r[1] for r in top) - 3, 460, max(r[3] for r in top) + 3)


def strip_links(page):
    if '/Annots' in page:
        del page[NameObject('/Annots')]


def cover_pdf(mock, kind):
    buf = io.BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=18 * mm, bottomMargin=16 * mm)
    st = {
        'h1': ParagraphStyle('h1', fontName='DVB', fontSize=20, leading=26, textColor=NAVY),
        'h2': ParagraphStyle('h2', fontName='DVB', fontSize=12, leading=17, textColor=TEAL, spaceBefore=8, spaceAfter=4),
        'p': ParagraphStyle('p', fontName='DV', fontSize=10, leading=15.5, wordWrap='CJK'),
        'cell': ParagraphStyle('cell', fontName='DV', fontSize=8.6, leading=12.2, wordWrap='CJK'),
        'cellb': ParagraphStyle('cellb', fontName='DVB', fontSize=8.6, leading=12.2, textColor=colors.white),
    }
    total = sum(q['marks'] for q in mock['qs'])
    mins = round(total * 1.6)
    story = [Paragraph(mix(f'9231 Further Pure Mathematics 1 — {mock["title"]}' + (' · Mark scheme' if kind == 'MS' else '')), st['h1']),
             Spacer(1, 4),
             Paragraph(mix(f'单元 1 · 2 · 4 · 6　|　{len(mock["qs"])} 题　|　共 {total} 分　|　建议用时 {mins} 分钟（按正式考试 120 分钟 / 75 分 ≈ 1.6 分钟每分）'), st['p']),
             Paragraph(mix(f'{mock["blurb"]}。题目均为你在 topical 合集里没有手写作答痕迹的题，按“与复习卷知识点的贴合度 → 年份新旧”挑选。'), st['p']),
             Spacer(1, 6)]
    rows = [[Paragraph(mix(h, True), st['cellb']) for h in ['题', '原卷出处', '单元', '分', '考点（对应复习卷）']]]
    for i, q in enumerate(mock['qs'], 1):
        rows.append([Paragraph(mix(str(i)), st['cell']), Paragraph(mix(q['src']), st['cell']),
                     Paragraph(mix(q['unit']), st['cell']), Paragraph(mix(str(q['marks'])), st['cell']),
                     Paragraph(mix(q['kp'] + '<br/>→ ' + q['rev']), st['cell'])])
    rows.append(['', '', Paragraph(mix('合计', True), st['cell']), Paragraph(mix(str(total), True), st['cell']), ''])
    t = Table(rows, colWidths=[9 * mm, 38 * mm, 30 * mm, 9 * mm, 88 * mm], repeatRows=1)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), NAVY),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('GRID', (0, 0), (-1, -2), 0.4, colors.HexColor('#b9c4cc')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -2), [colors.white, colors.HexColor('#f2f6f8')]),
        ('TOPPADDING', (0, 0), (-1, -1), 4), ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(t)
    if kind == 'QP':
        story += [Paragraph(mix('作答说明'), st['h2']),
                  Paragraph(mix('· 题目页为原卷页面原样保留（题号沿用原卷，页眉标注了本套 mock 的题号与分值）。直接在答题线上作答，或另用草稿纸并标好题号。'), st['p']),
                  Paragraph(mix('· 可用计算器和 MF19 公式表。非精确答案保留 3 位有效数字，角度保留 1 位小数。'), st['p']),
                  Paragraph(mix(f'· 评分标准在单独的 {mock["title"].replace(" ", "")}_MS.pdf 里，做完再看。'), st['p'])]
    else:
        story += [Paragraph(mix('使用说明'), st['h2']),
                  Paragraph(mix('· 每页页眉标注了它属于本套 mock 的哪一题；评分标准页为官方 MS 原样保留，所以同一页上可能出现原卷其他题的几行，忽略即可。'), st['p']),
                  Paragraph(mix('· 原卷题号与本套 mock 题号的对应关系见上表。'), st['p'])]
    doc.build(story)
    buf.seek(0)
    return PdfReader(buf)


def build(mock, kind, src):
    w = PdfWriter()
    for p in cover_pdf(mock, kind).pages:
        w.add_page(p)
    for i, q in enumerate(mock['qs'], 1):
        pages = q['qp'] if kind == 'QP' else q['ms']
        for k, pn in enumerate(pages, 1):
            page = src.pages[pn - 1]
            box = nav_box(page)
            strip_links(page)
            if box:
                if kind == 'QP':
                    label = f'{mock["title"]} · Question {i} of {len(mock["qs"])} · [{q["marks"]} marks] · page {k}/{len(pages)}'
                    page.merge_page(overlay(float(page.mediabox[2]), float(page.mediabox[3]), box, label))
                else:
                    label = f'{mock["title"]} · Mark scheme for Question {i}  (= {q["src"]})'
                    page.merge_page(overlay(float(page.mediabox[2]), float(page.mediabox[3]), box, label,
                                            sub='Rows belonging to other questions of the original paper may appear on this page — ignore them.'))
            w.add_page(page)
    w.add_metadata({'/Title': f'9231 FP1 {mock["title"]} ' + ('Question paper' if kind == 'QP' else 'Mark scheme')})
    w.compress_identical_objects(remove_identicals=True, remove_orphans=True)
    fn = f'{OUT}/{mock["title"].replace(" ", "")}_{kind}.pdf'
    with open(fn, 'wb') as f:
        w.write(f)
    print(fn)


for mock in MOCKS:
    for kind in ('QP', 'MS'):
        build(mock, kind, PdfReader(SRC))  # fresh reader so overlays never stack across mocks
