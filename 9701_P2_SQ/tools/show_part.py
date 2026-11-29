#!/usr/bin/env python3
"""Print original QP text near a part label: show_part.py <paper> <label> [lines]"""
import sys, json, glob, fitz
paper, label = sys.argv[1], sys.argv[2]
h = float(sys.argv[3]) if len(sys.argv) > 3 else 140
r = json.load(open(f'work/parsed_qp/{paper}.json'))
for q in r['questions']:
    for l in q['leaves']:
        if l['label'] == label:
            f = glob.glob(f'source-files/Original_Papers/*/QP/{paper}.pdf')[0]
            p = fitz.open(f)[l['anchor']['page'] - 1]
            y = l['anchor']['rect'][1]
            print(' '.join(p.get_text(clip=fitz.Rect(0, y - 4, 600, y + h)).split()))
