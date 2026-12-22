"""Build Unit 4 / Unit 5 notes: HTML -> one PNG per section + one PDF per unit.
Markup: «s25·12 o:w17·11» source tags, ⟦2⟧ mark-point pill, ⟨…⟩ small Chinese breakdown."""
import re, sys, io, pathlib
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, DictionaryObject, ArrayObject, FloatObject, NumberObject
from reportlab.pdfgen import canvas
HERE = pathlib.Path(__file__).resolve().parent
R = HERE / 'render'; OUT = HERE / 'out'; OUT.mkdir(exist_ok=True)
CHROME = '/opt/pw-browsers/chromium'
HEAD = ('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><link rel="stylesheet" href="style.css"><link rel="stylesheet" href="ip.css">'
        '<link rel="stylesheet" href="u2.css"><link rel="stylesheet" href="u45.css">{x}</head><body>\n')
TWO = {'6.2-A': .84, '6.1-C': .80, '8.3-A': .78, '8.3-B': .80, '8.3-C': .80}  # scale for sections that need two pages
def tags(m):
    out, old = [], False
    for t in m.group(1).split():
        if t.startswith('o:'):
            out.append(f'<span class="s o">{t[2:] if old else "9608 " + t[2:]}</span>'); old = True
        else: out.append(f'<span class="s">{t}</span>')
    return ''.join(out)
def render(text, pr):
    text = re.sub(r'\s*«([^»]+)»', lambda m: ' ' + tags(m), text)
    text = re.sub(r'\s*⟦([^⟧]+)⟧', lambda m: f'<span class="pts">{m[1] + " 点" if m[1].isdigit() else m[1]}</span>', text)
    text = re.sub(r'\s*⟨([^⟩]+)⟩', r'<span class="cn">\1</span>', text)
    text = re.sub(r'(<table class="cmp[^"]*"[^>]*>(?:\s*<colgroup>.*?</colgroup>)?\s*)(<tr><th.*?</tr>)', r'\1<thead>\2</thead>', text, flags=re.S)
    return HEAD.format(x='<link rel="stylesheet" href="print.css">' if pr else '') + text + '\n</body></html>'
def main(unit, extra=None, extra_after=None):
    srcs = sorted((HERE / f'u{unit}src').glob('*.src.html'))
    names = [f.name[:-9] for f in srcs]
    for f, n in zip(srcs, names):
        t = f.read_text(encoding='utf-8')
        (R / f'_{unit}_{n}.html').write_text(render(t, False), encoding='utf-8'); (R / f'_p{unit}_{n}.html').write_text(render(t, True), encoding='utf-8')
    pages = {}
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
        pg = b.new_page(viewport={'width': 900, 'height': 600}, device_scale_factor=2)
        for n in names[1:]:
            pg.goto(f'file://{R}/_{unit}_{n}.html'); pg.screenshot(path=str(OUT / f'{n}.png'), full_page=True)
        for n in names:
            pg.goto(f'file://{R}/_p{unit}_{n}.html')
            for sc in (.88, .84, .80, .76, .72):
                o = R / f'_p{unit}_{n}.pdf'
                pg.pdf(path=str(o), format='A4', print_background=True, scale=sc, margin=dict(top='11mm', bottom='13mm', left='0', right='0'))
                k = len(PdfReader(o).pages)
                if k == 1: break
            else:
                sc = TWO.get(n, .88); pg.pdf(path=str(o), format='A4', print_background=True, scale=sc, margin=dict(top='11mm', bottom='13mm', left='0', right='0')); k = len(PdfReader(o).pages)
            pages[n] = (k, sc)
        b.close()
    print(pages)
    w = PdfWriter(); starts = {}; skip = set()
    for n in names:
        starts[n] = len(w.pages); w.append(str(R / f'_p{unit}_{n}.pdf'))
        if extra and n == extra_after:
            starts['extra'] = len(w.pages)
            src, rng = extra; k = len(w.pages); w.append(src, pages=rng); skip |= set(range(k, len(w.pages)))
    total = len(w.pages)
    for i, page in enumerate(w.pages):
        if i == 0 or i in skip: continue
        W = float(page.mediabox.width); buf = io.BytesIO(); c = canvas.Canvas(buf, pagesize=(W, 842)); c.setFont('Helvetica', 9); c.setFillGray(.45)
        c.drawCentredString(W / 2, 16, f'{i + 1} / {total}'); c.save(); buf.seek(0); page.merge_page(PdfReader(buf).pages[0])
    cover = w.pages[0]; keep = []; n_l = 0
    for a in list(cover.get('/Annots', []) or []):
        o = a.get_object(); uri = str(o['/A'].get('/URI', '')) if o.get('/A') else ''
        if uri.startswith('https://toc.local/'):
            key = uri.rsplit('/', 1)[1]
            d = DictionaryObject({NameObject('/Type'): NameObject('/Annot'), NameObject('/Subtype'): NameObject('/Link'), NameObject('/Rect'): ArrayObject([FloatObject(x) for x in o['/Rect']]),
                NameObject('/Border'): ArrayObject([NumberObject(0)] * 3), NameObject('/Dest'): ArrayObject([w.pages[starts[key]].indirect_reference, NameObject('/Fit')])})
            keep.append(w._add_object(d)); n_l += 1
        else: keep.append(a)
    cover[NameObject('/Annots')] = ArrayObject(keep)
    for n in starts:
        if n != names[0]: w.add_outline_item(n, starts[n])
    out = OUT / f'CS9618_Unit{unit}_MS_notes.pdf'; w.compress_identical_objects(); w.write(str(out)); print(out, total, 'links', n_l)
if __name__ == '__main__':
    if '4' in sys.argv[1]: main(4, (str(HERE / 'render' / 'user_4.2_pages.pdf'), None), '4.1-F')
    if '5' in sys.argv[1]: main(5)
    if '6' in sys.argv[1]: main(6)
    if '7' in sys.argv[1]: main(7)
    if '8' in sys.argv[1]: main(8)
