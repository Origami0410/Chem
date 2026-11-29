#!/usr/bin/env python3
"""Pixel check: booklet QP pages must equal the source pages except header band and recorded marker rects."""
import json, sys, glob
import fitz
from PIL import Image, ImageChops
pkg = sys.argv[1]
rows = json.load(open(f'{pkg}/question_index.json'))
marks = json.load(open(f'{pkg}/scope_markers.json'))['qp']
by_page = {}
for m in marks:
    by_page.setdefault(m['book_page'], []).append(m)
book = fitz.open(glob.glob(f'{pkg}/*_Questions.pdf')[0])
zoom = 50 / 72
bad = 0
for r in rows:
    src = fitz.open(glob.glob(f'{pkg}/Original_Papers/*/QP/{r["sources"][0]["qp"]["file_name"]}')[0])
    for i, pn in enumerate(r['qp_pages']):
        bp = r['book_qp_page'] + i
        a = src[pn - 1].get_pixmap(matrix=fitz.Matrix(zoom, zoom), alpha=False)
        b = book[bp - 1].get_pixmap(matrix=fitz.Matrix(zoom, zoom), alpha=False)
        ia = Image.frombytes('RGB', (a.width, a.height), a.samples).convert('L')
        ib = Image.frombytes('RGB', (b.width, b.height), b.samples).convert('L')
        diff = ImageChops.difference(ia, ib).point(lambda v: 255 if v > 40 else 0)
        mask = Image.new('L', diff.size, 255)
        from PIL import ImageDraw
        dr = ImageDraw.Draw(mask)
        dr.rectangle([0, 0, diff.width, 22 * zoom], fill=0)
        for m in by_page.get(bp, []):
            for key in ('bar_rect', 'label_rect', 'tag_rect'):
                x0, y0, x1, y1 = m[key]
                dr.rectangle([(x0 - 2) * zoom, (y0 - 2) * zoom, (x1 + 2) * zoom, (y1 + 2) * zoom], fill=0)
        left = ImageChops.multiply(diff, mask)
        n = sum(1 for v in left.getdata() if v)
        if n > 3:
            bad += 1
            print('DIFF', r['id'], 'book p', bp, 'src p', pn, n, left.getbbox())
print('pages checked', sum(len(r['qp_pages']) for r in rows), 'pages with unexplained differences', bad)
