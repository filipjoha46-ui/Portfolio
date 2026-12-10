"""Trace the site map on aba-sheet.jpg into tools/diagrams/abacka-map.svg.
River in ink, streets in grey, labels redrawn as text. Needs numpy, scipy-free (PIL blur), matplotlib."""
import os
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
S = 4  # upscale before tracing
im = Image.open(os.path.join(ROOT, "assets/img/aba-sheet.jpg")).convert("L").crop((40, 350, 360, 798))
W, H = im.size
a = np.array(im)
a = a.astype(float)
# drop the printed labels and markers: small dark blobs, not the river
from scipy import ndimage
lab, n = ndimage.label(a < 150)
sizes = ndimage.sum(np.ones_like(a), lab, range(1, n + 1))
cms = ndimage.center_of_mass(np.ones_like(a), lab, range(1, n + 1))
boxes = [(176, 266, 250, 300), (218, 336, 290, 380)]  # Drottningbron, Åbacka labels
inbox = lambda y, x: any(x0 <= x <= x1 and y0 <= y <= y1 for x0, y0, x1, y1 in boxes)
small = np.isin(lab, [i + 1 for i, (s, c) in enumerate(zip(sizes, cms)) if s < 400 and inbox(*c)])
small = ndimage.binary_dilation(small, iterations=2) & (a > 60) | small
a[small] = 255


def trace(mask):
    m = Image.fromarray((mask * 255).astype(np.uint8)).resize((W * S, H * S), Image.BICUBIC)
    m = m.filter(ImageFilter.GaussianBlur(S * .6))
    z = np.array(m).astype(float) / 255
    cs = plt.contour(z, levels=[.5])
    out = []
    for seg_list in cs.allsegs:
        for seg in seg_list:
            if len(seg) < 12:
                continue
            pts = seg / S
            out.append("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts[::5]) + "Z")
    plt.close("all")
    return "".join(out)


river = trace(a < 90)
rm = (a >= 110) & (a < 225)
rm = ndimage.binary_closing(rm, iterations=2)
roads = trace(rm)
svg = f'''<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Map of central Linköping: the river Stångån running north to south, with the site Åbacka on the east bank just south of Drottningbron" style="width:100%;height:100%;display:block;font-family:var(--font)">
  <path d="{roads}" fill="#C9C7C1" fill-rule="evenodd"/>
  <path d="{river}" fill="currentColor" fill-rule="evenodd"/>
  <g fill="currentColor" font-size="9.5" letter-spacing=".02em">
    <text x="221" y="333" fill="#8A8882">Drottningbron</text>
    <text x="248" y="352" font-size="12" font-weight="500">Åbacka</text>
    <circle cx="242" cy="362" r="4.2"/>
    <circle cx="242" cy="362" r="9" fill="none" stroke="currentColor" stroke-width="1"/>
  </g>
</svg>
'''
open(os.path.join(ROOT, "tools/diagrams/abacka-map.svg"), "w", encoding="utf-8").write(svg)
print(len(svg))
