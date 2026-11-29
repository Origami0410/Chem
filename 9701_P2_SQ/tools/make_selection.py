#!/usr/bin/env python3
"""Assemble selection.json (skill data contract + unit fields) from parsed QP/MS and hand classifications.

Every value that needs subject judgment comes from config/classify/*.txt; this script only joins
those judgments to the verified label coordinates and MS row regions.
"""
import collections
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PQ, PM, CL = ROOT / 'work/parsed_qp', ROOT / 'work/parsed_ms', ROOT / 'config/classify'
SERIES_ORDER = {'w': 3, 's': 2, 'm': 1}
DUPLICATES = {f'w{y}': ('21', '23') for y in ('20', '21', '22', '23', '24', '25')}  # verified identical
MS_MISSING = {('s24', '22', 5): 'The published 9701/22 May/June 2024 mark scheme ends at Question 4; no official MS exists for Question 5 (PapaCambridge and two mirrors checked).'}
WITHDRAWN = {('w25', '21', '1(c)(iii)'), ('w25', '23', '1(c)(iii)'), ('w25', '22', '1(c)(iii)')}


def load_class(name):
    parts, topics = {}, {}
    for ln in (CL / f'{name}.txt').read_text().splitlines():
        if not ln.strip():
            continue
        if ln.startswith('Q'):
            q, t = ln.split('|', 1)
            topics[int(q[1:])] = t.strip()
            continue
        p = ln.split()
        parts[p[0]] = (p[1], [int(x[1:]) for x in p[2:]])
    return parts, topics


def ms_anchor_map(ms):
    out = collections.defaultdict(list)
    for pg in ms['pages']:
        for l in pg['labels']:
            if l['q']:
                out[l['label']].append({'page': pg['page'], 'rect': l['rect']})
    return out


def ms_clips(ms, q):
    pages = {p['page']: p for p in ms['pages']}
    clips = []
    for pn, y0, y1 in ms['regions'].get(str(q), []):
        pg = pages[pn]
        h = pg['header']
        labs = sorted({l['label'] for l in pg['labels'] if l['q'] == q and y0 - 1 <= l['rect'][1] <= y1})
        clips.append({'page': pn, 'rect': [round(h[0], 2), round(y0 - .8, 2), round(h[2], 2), round(y1 + .9, 2)],
                      'header_rect': [round(v, 2) for v in h], 'rows': [r for r in pg['rows'] if y0 - .5 <= r <= y1 + .5],
                      'labels': labs})
    return clips


def main():
    rows = []
    for f in sorted(PQ.glob('*.json')):
        qp = json.loads(f.read_text())
        name = qp['file'][:-4]
        _, sess, _, var = name.split('_')
        if sess in DUPLICATES and var == DUPLICATES[sess][1]:
            continue
        variants = list(DUPLICATES[sess]) if sess in DUPLICATES and var == DUPLICATES[sess][0] else [var]
        parts, topics = load_class(name)
        ms = json.loads((PM / f'{name.replace("_qp_", "_ms_")}.json').read_text())
        anchors = ms_anchor_map(ms)
        for q in qp['questions']:
            missing = MS_MISSING.get((sess, var, q['q']))
            scope_parts, unit_marks = [], collections.Counter()
            for l in q['leaves']:
                code, flags = parts[l['label']]
                unit = int(code.split('.')[0])
                unit_marks[unit] += l['marks']
                sp = {'label': l['label'], 'code': code, 'unit': unit, 'flag_units': flags, 'marks': l['marks'],
                      'qp_anchors': [{'page': l['anchor']['page'], 'rect': l['anchor']['rect']}],
                      'ms_anchors': [] if missing else anchors[l['label']]}
                if (sess, var, l['label']) in WITHDRAWN:
                    sp['withdrawn'] = True
                scope_parts.append(sp)
            main_unit, main_marks = sorted(unit_marks.items(), key=lambda kv: (-kv[1], kv[0]))[0]
            for sp in scope_parts:
                sp['scope'] = 'target' if sp['unit'] == main_unit else 'extra'
            sources = []
            for v in variants:
                msv = json.loads((PM / f'9701_{sess}_ms_{v}.json').read_text())
                sources.append({'variant': v, 'qp': {'file_name': f'9701_{sess}_qp_{v}.pdf'},
                                'ms': {'file_name': f'9701_{sess}_ms_{v}.pdf'},
                                'ms_pages': [] if missing else sorted({c[0] for c in msv['regions'].get(str(q['q']), [])})})
            row = {'session': sess, 'year': 2000 + int(sess[1:]), 'series': sess[0], 'variants': variants,
                   'question': q['q'], 'qp_pages': q['pages'], 'marks': q['total'], 'unit': main_unit,
                   'unit_marks': main_marks, 'share': round(main_marks / q['total'], 4), 'topic_en': topics[q['q']],
                   'codes': sorted({sp['code'] for sp in scope_parts if sp['scope'] == 'target'}, key=lambda c: [int(x) for x in c.split('.')]),
                   'flag_units': sorted({u for sp in scope_parts for u in sp['flag_units']}),
                   'sources': sources, 'ms_clips': [] if missing else ms_clips(ms, q['q']),
                   'scope_parts': scope_parts}
            if missing:
                row['ms_missing'] = missing
            if any(sp.get('withdrawn') for sp in scope_parts):
                row['note'] = 'Q1(c)(iii) was withdrawn by Cambridge (official MS: N/A); kept as printed.'
            rows.append(row)
    rows.sort(key=lambda r: (r['unit'], -r['share'], -r['year'], -SERIES_ORDER[r['series']], r['variants'][0], r['question']))
    count = collections.Counter()
    for r in rows:
        count[r['unit']] += 1
        r['id'] = f'U{r["unit"]:02d}-{count[r["unit"]]:02d}'
    out = ROOT / 'config/selection.json'
    out.write_text(json.dumps(rows, ensure_ascii=False, indent=1))
    print(len(rows), 'rows;', dict(sorted(count.items())))


if __name__ == '__main__':
    main()
