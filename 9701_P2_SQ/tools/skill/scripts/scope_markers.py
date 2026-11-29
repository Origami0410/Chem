"""Render explicit, manually reviewed scope anchors without classifying content."""
import fitz

COLORS = {'target': (0.0, .53, .35), 'extra': (.88, .34, .035)}


def validate_parts(row):
    parts = row.get('scope_parts')
    if not parts:
        raise ValueError(f'{row["id"]}: supply all minimum-label scope_parts and original QP/MS anchors')
    if len({p['label'] for p in parts}) != len(parts):
        raise ValueError(f'{row["id"]}: duplicate scope part label')
    for p in parts:
        if p.get('scope') not in COLORS or not isinstance(p.get('marks'), (int, float)) or p['marks'] < 0:
            raise ValueError(f'{row["id"]}/{p["label"]}: invalid scope or marks')
        for kind in ('qp', 'ms'):
            if not p.get(kind + '_anchors'):
                raise ValueError(f'{row["id"]}/{p["label"]}: missing {kind.upper()} label anchor')
            for a in p[kind + '_anchors']:
                r = fitz.Rect(a['rect'])
                if not isinstance(a.get('page'), int) or a['page'] < 1 or r.is_empty or r.is_infinite:
                    raise ValueError(f'{row["id"]}/{p["label"]}: invalid original label rectangle')
    if abs(sum(p['marks'] for p in parts) - row['marks']) > .001:
        raise ValueError(f'{row["id"]}: all displayed part marks must equal full original question marks')
    row['target_marks'] = sum(p['marks'] for p in parts if p['scope'] == 'target')
    row['extra_marks'] = sum(p['marks'] for p in parts if p['scope'] == 'extra')
    row['full_marks'] = row['marks']


def draw_scope_marks(page, source_page, row, kind, source_page_number, clip, offset=(0, 0)):
    clip = fitz.Rect(clip)
    dx, dy = offset
    words = page.get_text('words')
    records = []
    for part in row['scope_parts']:
        for ai, anchor in enumerate(part[kind + '_anchors']):
            if anchor['page'] != source_page_number:
                continue
            original = fitz.Rect(anchor['rect'])
            if not clip.intersects(original):
                continue
            if not clip.contains(original):
                raise ValueError(f'{row["id"]}/{part["label"]}: crop cuts through the original label')
            if not source_page.get_text(clip=original).strip():
                raise ValueError(f'{row["id"]}/{part["label"]}: anchor has no original text; visually recheck its bounds')
            label = fitz.Rect(original.x0 + dx, original.y0 + dy, original.x1 + dx, original.y1 + dy)
            center = (label.y0 + label.y1) / 2
            if 'before_rect' in anchor:
                v = fitz.Rect(anchor['before_rect'])
                bar = fitz.Rect(v.x0 + dx, v.y0 + dy, v.x1 + dx, v.y1 + dy)
            else:
                preceding = [w[2] for w in words if w[2] < label.x0 - .5
                             and abs((w[1] + w[3]) / 2 - center) < 3]
                right = label.x0 - 1.4
                left = max(right - 7, max(preceding, default=0) + 1.1)
                bar = fitz.Rect(left, center - 6.1, right, center + 6.1)
            if bar.is_empty or bar.width < 2.5 or bar.height < 10 or not page.rect.contains(bar):
                raise ValueError(f'{row["id"]}/{part["label"]}: insufficient safe space; set a checked before_rect or reserve a margin')
            if not (.5 <= label.x0 - bar.x1 <= 5) or not (bar.y0 <= center <= bar.y1):
                raise ValueError(f'{row["id"]}/{part["label"]}: colour block must sit immediately before this label')
            if any(bar.intersects(fitz.Rect(w[:4])) for w in words):
                raise ValueError(f'{row["id"]}/{part["label"]}: colour block would cover original text')
            box = fitz.Rect(label.x0 - .5, label.y0 + .5, label.x1 + .6, label.y1 - .3)
            color = COLORS[part['scope']]
            page.draw_rect(box, color=color, width=.65, fill=color, fill_opacity=.13, overlay=True)
            page.draw_rect(bar, color=color, width=0, fill=color, overlay=True)
            records.append({'group': row['id'], 'label': part['label'], 'scope': part['scope'],
                            'anchor_index': ai, 'source_page': source_page_number,
                            'book_page': len(page.parent), 'bar_rect': list(bar), 'label_rect': list(box)})
    return records


def validate_marker_coverage(rows, kind, records):
    expected = {(r['id'], p['label'], i) for r in rows for p in r['scope_parts']
                for i, _ in enumerate(p[kind + '_anchors'])}
    actual = [(m['group'], m['label'], m['anchor_index']) for m in records]
    if set(actual) != expected or len(actual) != len(set(actual)):
        raise ValueError(f'{kind.upper()}: missing, duplicated or cropped scope markers; compare explicit anchors to output pages')
