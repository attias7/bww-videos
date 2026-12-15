"""Cut a green-screen character sheet into separate RGBA pose PNGs.
Usage: python3 cut_sheet.py sheet.png outdir name1 name2 ... (reading order: rows top->bottom, left->right)"""
import sys, os
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

src, out, names = sys.argv[1], sys.argv[2], sys.argv[3:]
os.makedirs(out, exist_ok=True)
a = np.asarray(Image.open(src).convert("RGB")).astype(np.float32)
r, g, b = a[..., 0], a[..., 1], a[..., 2]
greenness = g - np.maximum(r, b)                      # >0 means green-dominant
alpha = np.clip(1 - (greenness - 40) / 60, 0, 1)      # soft key: <40 opaque, >100 transparent
# despill: pull green down to max(r,b) where it dominates
g2 = np.where(greenness > 0, np.maximum(r, b), g)
rgb = np.stack([r, g2, b], -1)
fg = alpha > 0.5
fg = ndimage.binary_opening(fg, iterations=2)
lab, n = ndimage.label(ndimage.binary_dilation(fg, iterations=int(sys.argv[0] and os.environ.get("DIL", "6"))))   # merge parts of one pose
objs = ndimage.find_objects(lab)
H = a.shape[0]
boxes = [(sl, (sl[0].stop - sl[0].start) * (sl[1].stop - sl[1].start)) for sl in objs]
boxes = [sl for sl, area in boxes if area > 0.01 * a.shape[0] * a.shape[1]]
rows = sorted(boxes, key=lambda sl: sl[0].start)
# group into rows by vertical centre
rows_g = []
for sl in rows:
    cy = (sl[0].start + sl[0].stop) / 2
    for rg in rows_g:
        if abs(rg[0] - cy) < H * 0.2: rg[1].append(sl); break
    else: rows_g.append([cy, [sl]])
ordered = [sl for _, rg in sorted(rows_g) for sl in sorted(rg, key=lambda s: s[1].start)]
print(len(ordered), "poses found")
for i, sl in enumerate(ordered):
    name = names[i] if i < len(names) else f"pose{i}"
    m = (lab[sl] == lab[sl][lab[sl] > 0][0]) if False else (lab[sl] > 0)
    al = alpha[sl] * m
    rgba = np.dstack([rgb[sl], al * 255]).clip(0, 255).astype(np.uint8)
    im = Image.fromarray(rgba, "RGBA")
    bb = im.getbbox(); im = im.crop(bb)
    im.save(os.path.join(out, name + ".png")); print(name, im.size)
