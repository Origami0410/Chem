"""Inline SVG for E-R diagrams. er(boxes, edges): boxes {name:(x,y)}, edges [(a,b,'1','M')]; a crow's foot is drawn at an 'M' end."""
def er(boxes, edges, w=None, h=None, bw=128, bh=34, scale=1.0):
    cx = {k: (x + bw / 2, y + bh / 2) for k, (x, y) in boxes.items()}
    W = w or max(x for x, _ in boxes.values()) + bw + 4; H = h or max(y for _, y in boxes.values()) + bh + 4
    o = [f'<svg width="{W*scale:.0f}" height="{H*scale:.0f}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    def end(a, b):
        (x1, y1), (x2, y2) = cx[a], cx[b]
        if abs(x2 - x1) >= abs(y2 - y1) and abs(y2 - y1) < bh: return (x1 + (bw / 2 if x2 > x1 else -bw / 2), y1, 1 if x2 > x1 else -1, 0)
        return (x1, y1 + (bh / 2 if y2 > y1 else -bh / 2), 0, 1 if y2 > y1 else -1)
    L = 'stroke="#2f4f86" stroke-width="1.8"'
    for a, b, ea, eb in edges:
        A, B = end(a, b), end(b, a)
        o.append(f'<line x1="{A[0]}" y1="{A[1]}" x2="{B[0]}" y2="{B[1]}" {L}/>')
        for (x, y, dx, dy), e in ((A, ea), (B, eb)):
            if e == 'M':
                for s in (-9, 9): o.append(f'<line x1="{x + dx*15}" y1="{y + dy*15}" x2="{x + (s if dy else 0)}" y2="{y + (s if dx else 0)}" stroke="#c0561b" stroke-width="2.2"/>')
    for k, (x, y) in boxes.items():
        o.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" fill="#fff" stroke="#333" stroke-width="1.4"/>'
                 f'<text x="{x + bw/2}" y="{y + bh/2 + 4.5}" text-anchor="middle" font-family="DejaVu Sans Mono, monospace" font-size="13" fill="#111">{k}</text>')
    return '<div class="er">' + ''.join(o) + '</svg></div>'
