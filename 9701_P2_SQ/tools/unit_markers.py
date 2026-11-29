"""Scope markers for the unit-sectioned booklets (extends the skill's scope_markers rules).

Each manually classified minimal part gets, immediately before its original label:
a solid block (green = this section's unit, orange = another unit), a pale box on the label,
a small syllabus code (e.g. 5.2) and, for Unit 1-8 parts that need Unit 9-22 knowledge,
a purple "+U10" style tag. Nothing is classified here; anchors come from selection.json.
"""
import fitz

COLORS = {'target': (0.0, .53, .35), 'extra': (.88, .34, .035)}
PURPLE = (.42, .22, .66)
TAG_SIZE = 6.0


def _tf(rect, tf):
    s, ox, oy, cx, cy = tf
    return fitz.Rect((rect[0] - cx) * s + ox, (rect[1] - cy) * s + oy, (rect[2] - cx) * s + ox, (rect[3] - cy) * s + oy)


def _width(text, bold=False):
    return fitz.get_text_length(text, fontname='hebo' if bold else 'helv', fontsize=TAG_SIZE)


def _free(rect, words, page):
    if rect.x0 < 2 or rect.x1 > page.rect.width - 2 or rect.y0 < 22:
        return False
    return not any(rect.intersects(fitz.Rect(w[:4])) for w in words)


def draw(page, source_page, row, kind, source_pn, clip, tf=(1, 0, 0, 0, 0), margin_x=None):
    """tf = (scale, out_x, out_y, clip_x, clip_y): output = (src - clip) * scale + out."""
    clip = fitz.Rect(clip)
    words = page.get_text('words')
    records = []
    for part in row['scope_parts']:
        for ai, anchor in enumerate(part[kind + '_anchors']):
            if anchor['page'] != source_pn:
                continue
            original = fitz.Rect(anchor['rect'])
            if not clip.intersects(original):
                continue
            if not clip.contains(original):
                raise ValueError(f'{row["id"]}/{part["label"]}: crop cuts through the original label')
            if not source_page.get_text(clip=original).strip():
                raise ValueError(f'{row["id"]}/{part["label"]}: anchor has no original text')
            label = _tf(original, tf)
            center = (label.y0 + label.y1) / 2
            if 'before_rect' in anchor:
                bar = _tf(fitz.Rect(anchor['before_rect']), tf)
            else:
                preceding = [w[2] for w in words if w[2] < label.x0 - .5 and abs((w[1] + w[3]) / 2 - center) < 3]
                right = label.x0 - 1.4
                left = max(right - 7, max(preceding, default=0) + 1.1)
                bar = fitz.Rect(left, center - 6.1, right, center + 6.1)
            if bar.is_empty or bar.width < 2.5 or bar.height < 10 or not page.rect.contains(bar):
                raise ValueError(f'{row["id"]}/{part["label"]}: insufficient safe space before the label')
            if not (.5 <= label.x0 - bar.x1 <= 5) or not (bar.y0 <= center <= bar.y1):
                raise ValueError(f'{row["id"]}/{part["label"]}: colour block must sit immediately before the label')
            if any(bar.intersects(fitz.Rect(w[:4])) for w in words):
                raise ValueError(f'{row["id"]}/{part["label"]}: colour block would cover original text')
            color = COLORS[part['scope']]
            box = fitz.Rect(label.x0 - .5, label.y0 + .5, label.x1 + .6, label.y1 - .3)
            page.draw_rect(box, color=color, width=.65, fill=color, fill_opacity=.13, overlay=True)
            page.draw_rect(bar, color=color, width=0, fill=color, overlay=True)
            # syllabus code + optional cross-block tag
            code = part['code']
            flag = ('+U' + '/'.join(str(u) for u in part['flag_units'])) if part['flag_units'] else ''
            wc, wf = _width(code), (_width(flag, True) + 1.2 if flag else 0)
            tw = wc + wf
            base = center + 2.0
            spot = None
            x_r = (margin_x if margin_x is not None else bar.x0 - 1.2)
            for _ in range(4):
                cand = fitz.Rect(x_r - tw, center - 3.6, x_r, center + 2.8)
                if _free(cand, words, page):
                    spot = ('left', x_r - tw, base)
                    break
                hits = [fitz.Rect(w[:4]) for w in words if cand.intersects(fitz.Rect(w[:4]))]
                x_r = min([h.x0 for h in hits] + [x_r]) - 1.5
            if spot is None:
                for name, y in (('above', label.y0 - 1.0), ('below', label.y1 + 5.2)):
                    cand = fitz.Rect(bar.x0, y - 4.4, bar.x0 + tw, y + .8)
                    if _free(cand, words, page):
                        spot = (name, bar.x0, y)
                        break
            if spot is None:
                raise ValueError(f'{row["id"]}/{part["label"]}: no free space for the syllabus code tag')
            _, tx, ty = spot
            page.insert_text((tx, ty), code, fontname='helv', fontsize=TAG_SIZE, color=color, overlay=True)
            if flag:
                page.insert_text((tx + wc + 1.2, ty), flag, fontname='hebo', fontsize=TAG_SIZE, color=PURPLE, overlay=True)
            tag = fitz.Rect(tx, ty - 4.4, tx + tw, ty + .8)
            words.append((tag.x0, tag.y0, tag.x1, tag.y1, code))
            records.append({'group': row['id'], 'label': part['label'], 'scope': part['scope'], 'code': code,
                            'flag_units': part['flag_units'], 'anchor_index': ai, 'source_page': source_pn,
                            'book_page': len(page.parent), 'bar_rect': [round(v, 2) for v in bar],
                            'label_rect': [round(v, 2) for v in box], 'tag': spot[0], 'tag_rect': [round(v, 2) for v in tag]})
    return records


def validate_coverage(rows, kind, records):
    expected = {(r['id'], p['label'], i) for r in rows for p in r['scope_parts'] for i, _ in enumerate(p[kind + '_anchors'])}
    actual = [(m['group'], m['label'], m['anchor_index']) for m in records]
    if set(actual) != expected or len(actual) != len(set(actual)):
        miss = sorted(expected - set(actual))[:8]
        raise ValueError(f'{kind.upper()}: missing, duplicated or cropped scope markers, e.g. {miss}')
