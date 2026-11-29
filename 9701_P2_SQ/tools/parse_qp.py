#!/usr/bin/env python3
"""Parse CAIE 9701 Paper 2 question papers into question / part trees with label anchors.

Used only to locate labels, marks and page ranges. Every resulting label is checked against
[Total: n] and the official MS labels; subject classification is done separately by hand.
"""
import json
import re
import sys
from pathlib import Path
import fitz

ROMAN = ['i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii', 'ix', 'x']
NOISE = re.compile(r'DO NOT WRITE IN THIS MARGIN|© UCLES|© Cambridge University Press|\[Turn over|PapaCambridge|papacambridge')


LABEL_RE = re.compile(r'\s*(?:(?P<q>\d{1,2})(?=\s|$))?\s*(?:\((?P<L>[a-z])\)(?=\s|$|\())?\s*(?:\((?P<R>i|ii|iii|iv|v|vi|vii|viii|ix|x)\)(?=\s|$))?')


def spans(page):
    """Horizontal spans with char boxes, so labels fused with text ("(c) (i) ...") are split exactly."""
    out = []
    for b in page.get_text('rawdict')['blocks']:
        for l in b.get('lines', []):
            if l['dir'][0] < 0.99:  # rotated margin text
                continue
            for s in l['spans']:
                chars = s['chars']
                t = ''.join(c['c'] for c in chars)
                if t.strip():
                    out.append({'t': t, 'chars': chars, 'b': [round(v, 2) for v in s['bbox']],
                                'bold': 'Bold' in s['font'], 'obf': s['font'] == 'AllAndNone', 'size': s['size']})
    return out


def char_box(chars, i, j):
    r = fitz.Rect(chars[i]['bbox'])
    for c in chars[i + 1:j]:
        r |= fitz.Rect(c['bbox'])
    return [round(v, 2) for v in r]


def labels_in(s):
    """Leading question/part labels of a span, with exact glyph rectangles."""
    if not (s['bold'] or s['obf']) or s['size'] < 9:
        return []
    m = LABEL_RE.match(s['t'])
    found = []
    for kind in ('q', 'L', 'R'):
        if m and m.group(kind):
            i, j = m.span(kind)
            if kind != 'q':
                i, j = i - 1, j + 1
            found.append((kind, m.group(kind), char_box(s['chars'], i, j)))
    out = []
    for kind, val, box in found:
        x0 = box[0]
        if kind == 'L' and x0 >= 76 and val in ROMAN:
            kind = 'R'
        if kind == 'q' and x0 < 62:
            out.append((kind, int(val), box))
        elif kind == 'L' and 55 <= x0 < 77:
            out.append((kind, val, box))
        elif kind == 'R' and 76 <= x0 < 101:
            out.append((kind, val, box))
        else:
            return out
    return out


def parse(path):
    doc = fitz.open(path)
    tokens = []   # ordered label / mark tokens
    texts = []    # (page, y, x, text) for content
    page_h = doc[0].rect.height
    last_page = len(doc)
    for pn in range(1, len(doc)):
        txt = doc[pn].get_text()
        if ('The Periodic Table of Elements' in txt or 'Important values, constants and standards' in txt) and not re.search(r'\[\d+\]|\[Total', txt):
            last_page = pn
            break
    for pn in range(1, last_page):
        page = doc[pn]
        for s in spans(page):
            t = s['t'].strip()
            x0, y0, x1, y1 = s['b']
            if y0 < 52 or y0 > page_h - 38:      # page number / footer band (marks are never filtered)
                if not re.search(r'\[\d+\]|\[Total', t):
                    continue
            labs = labels_in(s)
            for kind, val, box in labs:
                tokens.append((kind, pn + 1, box[1], box[0], val, box))
            if labs:
                k = labs[-1][2][2]
                t = ''.join(c['c'] for c in s['chars'] if c['bbox'][0] >= k - .1).strip()
                if not t:
                    continue
            if not s['bold'] or s['obf']:
                mt = re.search(r'\[Total:\s*(\d+)\]', t)
                if mt:
                    tokens.append(('T', pn + 1, y0, x0, int(mt.group(1)), s['b']))
                    continue
                for mm in re.finditer(r'\[(\d+)\]', t):
                    if x1 > 440:
                        tokens.append(('M', pn + 1, y0, x1, int(mm.group(1)), s['b']))
            if not NOISE.search(t):
                texts.append((pn + 1, y0, x0, t))
    order = {'q': 0, 'L': 1, 'R': 2, 'M': 3, 'T': 4}
    tokens.sort(key=lambda k: (k[1], round(k[2] / 3), k[3], order[k[0]]))
    questions = []
    q = L = R = None
    cur = None
    for kind, pn, y, x, val, rect in tokens:
        if kind == 'q':
            if questions and val != questions[-1]['q'] + 1:
                continue  # a bold number that is not the next question (e.g. inside a table)
            if not questions and val != 1:
                continue
            q = {'q': val, 'start': [pn, y], 'rect': rect, 'parts': [], 'total': None, 'end': None}
            questions.append(q)
            L = R = None
            cur = q
        elif q is None:
            continue
        elif kind == 'L':
            L = {'label': f'{q["q"]}({val})', 'path': [val], 'anchor': {'page': pn, 'rect': rect}, 'marks': 0, 'children': []}
            q['parts'].append(L)
            R = None
            cur = L
        elif kind == 'R':
            parent = L if L is not None else q
            base = L['label'] if L is not None else f'{q["q"]}'
            R = {'label': f'{base}({val})', 'path': (L['path'] if L else []) + [val], 'anchor': {'page': pn, 'rect': rect}, 'marks': 0, 'children': []}
            (L['children'] if L is not None else q['parts']).append(R)
            cur = R
        elif kind == 'M':
            if cur is q:
                q.setdefault('stem_marks', 0)
                q['stem_marks'] += val
            else:
                cur['marks'] += val
                cur.setdefault('mark_pos', []).append([pn, y])
        elif kind == 'T':
            if q['total'] is None:
                q['total'] = val
                q['end'] = [pn, y + 14]
    # leaves
    for qq in questions:
        leaves = []
        for p in qq['parts']:
            if p['children']:
                if p['marks']:
                    p['parent_marks_warning'] = True
                leaves += p['children']
            else:
                leaves.append(p)
        qq['leaves'] = leaves
        qq['leaf_sum'] = sum(l['marks'] for l in leaves)
    # text segments per leaf (for manual classification)
    for qi, qq in enumerate(questions):
        nxt = questions[qi + 1]['start'] if qi + 1 < len(questions) else [last_page + 1, 0]
        seq = []
        for p in qq['parts']:
            seq.append(p)
            seq += p['children']
        bounds = [(n['anchor']['page'], n['anchor']['rect'][1] - 1, n) for n in seq]
        def node_at(pn, y):
            cur = None
            for bp, by, n in bounds:
                if (pn, y) >= (bp, by):
                    cur = n
            return cur
        stem = []
        for pn, y, x, t in texts:
            if (pn, y) < (qq['start'][0], qq['start'][1] - 1) or (pn, y) >= (nxt[0], nxt[1] - 1):
                continue
            if re.fullmatch(r'[.\s…]+', t):
                continue
            n = node_at(pn, y)
            if n is None:
                stem.append(t)
            else:
                n.setdefault('text', []).append(t)
        qq['stem'] = ' '.join(stem)
        for n in seq:
            n['text'] = re.sub(r'\s+', ' ', ' '.join(n.get('text', [])))[:900]
        qq['pages'] = list(range(qq['start'][0], (qq['end'] or nxt)[0] + 1))
    return {'file': Path(path).name, 'pages': len(doc), 'last_q_page': last_page, 'questions': questions}


if __name__ == '__main__':
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for f in sys.argv[2:]:
        r = parse(f)
        (out / (Path(f).stem + '.json')).write_text(json.dumps(r, ensure_ascii=False, indent=1))
        bad = [(q['q'], q['total'], q['leaf_sum'], q.get('stem_marks')) for q in r['questions'] if q['total'] != q['leaf_sum'] or q.get('stem_marks')]
        print(r['file'], len(r['questions']), sum(q['total'] or 0 for q in r['questions']), sum(len(q['leaves']) for q in r['questions']), 'BAD' if bad else '', bad)
