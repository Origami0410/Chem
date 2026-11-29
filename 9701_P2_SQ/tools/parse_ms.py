#!/usr/bin/env python3
"""Locate MS table header, row rulings and Question-column labels (after remove_rotation)."""
import json
import re
import sys
from pathlib import Path
import fitz

LAB = re.compile(r'^(\d{1,2})((?:\([a-z]{1,4}\))*)$')


def rulings(page):
    hs, vs = [], []
    for d in page.get_drawings():
        for it in d['items']:
            if it[0] == 'l':
                a, b = it[1], it[2]
                if abs(a.y - b.y) < .6 and abs(a.x - b.x) > 20:
                    hs.append((min(a.x, b.x), max(a.x, b.x), (a.y + b.y) / 2))
                elif abs(a.x - b.x) < .6 and abs(a.y - b.y) > 5:
                    vs.append(((a.x + b.x) / 2, min(a.y, b.y), max(a.y, b.y)))
            elif it[0] == 're':
                r = it[1]
                if r.height < 1.6 and r.width > 20:
                    hs.append((r.x0, r.x1, (r.y0 + r.y1) / 2))
                elif r.width < 1.6 and r.height > 5:
                    vs.append(((r.x0 + r.x1) / 2, r.y0, r.y1))
    return hs, vs


def parse(path):
    doc = fitz.open(path)
    pages = []
    for pn, page in enumerate(doc):
        page.remove_rotation()
        words = page.get_text('words')
        heads = [w for w in words if w[4] == 'Question']
        head = None
        for h in heads:
            same = [w[4] for w in words if abs(w[1] - h[1]) < 3]
            if 'Answer' in same and ('Marks' in same or 'Mark' in same):
                head = h
                break
        if head is None:
            continue
        hs, vs = rulings(page)
        W = page.rect.width
        hs = [h for h in hs if h[0] >= 0 and h[1] <= W and h[2] < page.rect.height - 48]  # drop mirror footer rules
        vs = [v for v in vs if 0 <= v[0] <= W]
        ans = [w for w in words if w[4] == 'Answer' and abs(w[1] - head[1]) < 3][0]
        colx = [v[0] for v in vs if head[2] < v[0] < ans[0] and v[1] <= head[3] and v[2] >= head[1]]
        qcol_right = min(colx) if colx else (head[2] + ans[0]) / 2
        qcol_left = max([v[0] for v in vs if v[0] < head[0] and v[1] <= head[3] and v[2] >= head[1]] or [head[0] - 6])
        # a row boundary is a ruling that crosses the Question column
        cross = sorted(h[2] for h in hs if h[0] <= (qcol_left + qcol_right) / 2 <= h[1])
        ys = []
        for y in cross:
            if not ys or y - ys[-1] > 1.2:
                ys.append(y)
            else:
                ys[-1] = max(ys[-1], y)
        above = [y for y in ys if y <= head[1] + .5]
        below = [y for y in ys if y >= head[3] - .5]
        if not above or not below:
            continue
        while len(below) > 1 and below[1] - below[0] < 8:   # double rule under the header row
            below = below[1:]
        seg = [h for h in hs if abs(h[2] - below[0]) < 1.3]
        left = min(h[0] for h in seg)
        right = max(h[1] for h in seg)
        header = [left - .8, above[-1] - .8, right + .8, below[0] + .8]
        long_h = ys
        vbottom = max([v[2] for v in vs if abs(v[0] - left) < 2 and v[1] >= below[0] - 1 and v[2] < page.rect.height - 30] or [ys[-1]])
        if vbottom > long_h[-1] + 3:
            long_h = ys + [round(vbottom, 2)]
        labels = []
        for w in words:
            if w[1] > below[0] and w[3] <= long_h[-1] + 1 and w[0] >= left - 1 and w[2] <= qcol_right + 1:
                t = w[4].strip()
                m = LAB.match(t)
                if m:
                    labels.append({'label': t, 'q': int(m.group(1)), 'rect': [round(v, 2) for v in w[:4]]})
                elif t not in ('',):
                    labels.append({'label': t, 'q': None, 'rect': [round(v, 2) for v in w[:4]], 'odd': True})
        body_rows = [y for y in long_h if y >= below[0] - .5]
        # a second table (new question) can start lower on the same page with its own header row
        subheaders = []
        for h2 in heads:
            if h2[1] > head[3] + 5 and {'Answer'} <= {w[4] for w in words if abs(w[1] - h2[1]) < 3}:
                tops = [y for y in ys if y <= h2[1] + .5]
                bots = [y for y in ys if y >= h2[3] - .5]
                if tops and bots:
                    subheaders.append([round(tops[-1], 2), round(bots[0], 2)])
        pages.append({'page': pn + 1, 'size': [page.rect.width, page.rect.height], 'header': header,
                      'rows': body_rows, 'left': left, 'right': right, 'qcol_right': qcol_right, 'labels': labels,
                      'subheaders': subheaders})
    fixes = json.loads((Path(__file__).resolve().parent.parent / 'config' / 'ms_label_fixes.json').read_text()).get(Path(path).name, [])
    for fx in fixes:
        hit = [l for pg in pages if pg['page'] == fx['page'] for l in pg['labels'] if l['label'] == fx['from'] and abs(l['rect'][1] - fx['y']) < 3]
        if len(hit) != 1:
            raise ValueError(f'label fix not matched exactly once: {path} {fx}')
        m = LAB.match(fx['to'])
        hit[0].update(label=fx['to'], q=int(m.group(1)), printed=fx['from'])
        hit[0].pop('odd', None)
    return {'file': Path(path).name, 'pages': pages}


def regions(ms):
    """Per question number: list of (page, y0, y1) row-aligned regions of the table body."""
    out = {}
    prev_q = None
    for pg in ms['pages']:
        labs = sorted([l for l in pg['labels'] if l['q']], key=lambda l: l['rect'][1])
        rows = pg['rows']
        top, bottom = rows[0], rows[-1]
        def row_top(y):
            c = [r for r in rows if r <= y + .5]
            return c[-1] if c else top
        segs = []   # (q, start)
        if prev_q is not None and (not labs or row_top(labs[0]['rect'][1]) - top > 3):
            segs.append((prev_q, top))
        for l in labs:
            if not segs or segs[-1][0] != l['q']:
                segs.append((l['q'], row_top(l['rect'][1])))
        stops = [t for t, _ in pg.get('subheaders', [])]
        for i, (q, y0) in enumerate(segs):
            y1 = segs[i + 1][1] if i + 1 < len(segs) else bottom
            for t in stops:
                if y0 + 1 < t < y1 + .5:   # end at the previous table's own bottom rule, before the new header
                    y1 = max([r for r in rows if y0 + 1 < r < t - 2] or [t])
            if y1 - y0 > 4:
                out.setdefault(q, []).append([pg['page'], round(y0, 2), round(y1, 2)])
        if segs:
            prev_q = segs[-1][0]
    return out


if __name__ == '__main__':
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for f in sys.argv[2:]:
        r = parse(f)
        r['regions'] = regions(r)
        (out / (Path(f).stem + '.json')).write_text(json.dumps(r, ensure_ascii=False, indent=1))
        odd = sorted({l['label'] for p in r['pages'] for l in p['labels'] if l.get('odd')})
        print(r['file'], 'table pages', [p['page'] for p in r['pages']], 'questions', sorted(r['regions']), 'odd', odd[:12])
