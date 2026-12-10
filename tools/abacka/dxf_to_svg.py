"""Turn Filip's Åbacka sofa drawing (DXF) into three line drawings for the case page.

Only the visible outlines are used (no hidden lines, border or title block).
The side view is drawn rotated on the sheet; here it is turned upright.
Each continuous line becomes one SVG path with pathLength=1 so CSS can draw it in.

    python3 tools/abacka/dxf_to_svg.py   (needs ezdxf)
"""
import os
import ezdxf

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "abacka-drawing.dxf")
OUT = os.path.join(HERE, "..", "diagrams")

doc = ezdxf.readfile(SRC)
segs = {"side": [], "front": [], "top": []}


def view_of(pts):
    x = sum(p[0] for p in pts) / len(pts)
    y = sum(p[1] for p in pts) / len(pts)
    if x < 100:
        return "side"
    return "front" if y > 245 else "top"


for e in doc.modelspace():
    if e.dxf.layer != "Visible" or e.dxftype() not in ("LINE", "ARC"):
        continue
    if e.dxftype() == "LINE":
        pts = [(e.dxf.start.x, e.dxf.start.y), (e.dxf.end.x, e.dxf.end.y)]
    else:
        pts = [(p.x, p.y) for p in e.flattening(0.004)]
    segs[view_of(pts)].append(pts)

# map sheet coordinates to drawing coordinates (y down); the side view is turned upright
MAP = {
    "side": lambda x, y: (y, x),     # rotate -90°: the floor (right on the sheet) comes to the bottom
    "front": lambda x, y: (x, -y),
    "top": lambda x, y: (x, -y),
}


def chain(polys, tol=1e-4):
    """Join segments that meet end to end, so one stroke draws as one line."""
    key = lambda p: (round(p[0] / tol), round(p[1] / tol))
    polys = [list(p) for p in polys]
    ends = {}
    for i, p in enumerate(polys):
        ends.setdefault(key(p[0]), []).append(i)
        ends.setdefault(key(p[-1]), []).append(i)
    used, out = set(), []
    for i in range(len(polys)):
        if i in used:
            continue
        used.add(i)
        line = polys[i][:]
        for direction in (0, 1):
            while True:
                tip = line[-1] if direction == 0 else line[0]
                nxt = [j for j in ends.get(key(tip), []) if j not in used]
                if not nxt:
                    break
                j = nxt[0]
                used.add(j)
                p = polys[j]
                if key(p[0]) != key(tip):
                    p = p[::-1]
                line = line + p[1:] if direction == 0 else p[::-1][:-1] + line
        out.append(line)
    return out


LABELS = {
    "side": "Side view of the Åbacka sofa: one slat profile with a short, upright seat on one side of the backrest and a long, reclined seat on the other, on a low base",
    "front": "Front view of the Åbacka sofa: a row of slats whose backrest steps down towards the ends",
    "top": "Plan view of the Åbacka sofa: the slats seen from above, with the seat edge curving along its length",
}

for name, polys in segs.items():
    lines = chain([[MAP[name](*p) for p in poly] for poly in polys])
    xs = [p[0] for l in lines for p in l]
    ys = [p[1] for l in lines for p in l]
    pad = 0.8
    x0, y0 = min(xs) - pad, min(ys) - pad
    w, h = max(xs) - min(xs) + 2 * pad, max(ys) - min(ys) + 2 * pad
    paths = []
    for l in lines:
        cx = (sum(p[0] for p in l) / len(l) - x0) / w          # 0..1 across: drawing sweeps left to right
        d = "M" + " ".join(f"{(p[0]-x0):.3f} {(p[1]-y0):.3f}" for p in l)
        paths.append(f'<path d="{d}" pathLength="1" style="--d:{cx:.2f}"/>')
    svg = (f'<svg class="dxf" viewBox="0 0 {w:.2f} {h:.2f}" xmlns="http://www.w3.org/2000/svg" role="img" '
           f'aria-label="{LABELS[name]}" style="width:100%;height:100%;display:block">'
           f'<g fill="none" stroke="currentColor" stroke-width="{w/900:.4f}" stroke-linecap="round" stroke-linejoin="round">'
           + "".join(paths) + "</g></svg>")
    with open(os.path.join(OUT, f"abacka-{name}.svg"), "w", encoding="utf-8") as f:
        f.write(svg)
    print(name, len(polys), "->", len(lines), f"{w:.1f}x{h:.1f}", len(svg) // 1024, "kB")
