#!/usr/bin/env python3
"""Compose the 'real footage' reel: recorded phone clips + GSC proof + word-by-word captions + voice + music.
Usage: python3 compose.py  (run inside settorank/real01)"""
import json, os, subprocess, math, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.join(HERE, "..", "..", "sbr", "kit")
FONTS = os.path.join(HERE, "..", "..", "kit", "fonts")
FB = os.path.join(FONTS, "Poppins-Bold.ttf")
W, H, FPS = 1080, 1920, 30
VER = os.environ.get("VER", "")          # "" = original cut, "b" = dream ending (no clicks/position)
spec = json.load(open(os.path.join(HERE, "shots_b.json" if VER == "b" else "shots.json")))
TEMPO = spec["tempo"]
VOICE = os.path.join(HERE, "..", "voices", "real01b.mp3" if VER == "b" else "real01.mp3")
OUT = os.path.join(HERE, "..", "out", "real01b_not_a_contractors_website.mp4" if VER == "b" else "real01_not_a_contractors_website.mp4")
CLIPS = {"L": "clips_b"} if VER == "b" else {}
os.makedirs(os.path.dirname(OUT), exist_ok=True)

def S(t): return t / TEMPO           # voice time -> video time
_fc = {}
def font(sz):
    sz = int(sz)
    if sz not in _fc: _fc[sz] = ImageFont.truetype(FB, sz)
    return _fc[sz]
def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def eio(x): x = max(0, min(1, x)); return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2

# ---------------- timeline ----------------
shots = [dict(s) for s in spec["shots"]]
shots.insert([i for i, s in enumerate(shots) if s["id"] == "J"][0] + 1, {"id": "K", "t0": 35.30, "t1": 41.55 if VER == "b" else 43.30})
for s in shots: s["a"], s["b"] = S(s["t0"]), S(s["t1"])
DUR = shots[-1]["b"]

# zoom keyframes per shot: list of (voice_time, scale, cx_frac, cy_frac)
ZOOM = {
    "A": [(0.0, 1.0, .5, .35), (3.1, 1.08, .5, .35), (3.3, 1.32, .32, .12), (4.24, 1.36, .32, .12)],
    "C": [(6.4, 1.0, .5, .5), (8.3, 1.0, .5, .5), (8.6, 1.1, .5, .58), (11.2, 1.12, .5, .6)],
    "E1": [(13.76, 1.15, .45, .5), (14.92, 1.25, .45, .5)],
    "E2": [(14.92, 1.1, .5, .4), (16.12, 1.18, .5, .4)],
    "E3": [(16.12, 1.0, .5, .5), (18.0, 1.12, .5, .4)],
    "F": [(18.0, 1.0, .5, .4), (21.6, 1.1, .5, .35)],
    "G": [(21.6, 1.0, .5, .5), (23.2, 1.0, .5, .5), (23.5, 1.18, .5, .45), (27.0, 1.18, .5, .5), (30.0, 1.05, .5, .5)],
    "I": [(30.0, 1.05, .5, .3), (31.94, 1.15, .5, .3)],
}
def zoom_at(sid, vt):
    k = ZOOM.get(sid)
    if not k: return 1.0 + 0.04 * 0, .5, .5
    if vt <= k[0][0]: return k[0][1:]
    for (t0, *a), (t1, *b) in zip(k, k[1:]):
        if vt <= t1:
            u = eio((vt - t0) / max(1e-6, t1 - t0)); return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))
    return k[-1][1:]

def apply_zoom(img, s, cx, cy):
    if abs(s - 1) < 1e-3: return img
    cw, ch = W / s, H / s
    x0 = min(max(cx * W - cw / 2, 0), W - cw); y0 = min(max(cy * H - ch / 2, 0), H - ch)
    return img.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))

# ---------------- GSC proof shot (K) ----------------
GSC = Image.open(os.path.join(HERE, "gsc1.png")).convert("RGB")
GW, GH = GSC.size
GSC2 = Image.open(os.path.join(HERE, "gsc2.png")).convert("RGB")
# tiles in image px: clicks 0-173, impressions 173-347, position 520-694; tile rows 0-104
TILES = {"all": (0, 0, GW, GH), "impr": (173, 0, 347, 104), "clicks": (0, 0, 173, 104), "pos": (520, 0, 694, 104)}
TILES.update({"all2": (0, 0, GSC2.size[0], GSC2.size[1]), "impr2": (174, 0, 347, 102)})
KKEY = [(35.30, "all"), (35.9, "impr"), (37.55, "impr"), (37.85, "clicks"), (39.6, "clicks"), (39.9, "pos"), (43.3, "pos")]
if VER == "b":
    KKEY = [(35.30, "all"), (35.9, "impr"), (37.70, "impr"), (37.701, "all2"), (38.3, "all2"), (38.9, "impr2"), (41.55, "impr2")]
def gsc_frame(vt):
    # choose target box (interpolate between keyframes)
    def box_of(n):
        x0, y0, x1, y1 = TILES[n]
        if n in ("all", "all2"): return (x0, y0, x1, y1)
        pad = 30; return (x0 - pad, y0 - pad, x1 + pad, y1 + pad * 3)
    bx = box_of(KKEY[0][1]); card = KKEY[0][1]
    for (t0, n0), (t1, n1) in zip(KKEY, KKEY[1:]):
        if t0 <= vt <= t1:
            a, b = box_of(n0), box_of(n1); u = eio((vt - t0) / (t1 - t0)); bx = tuple(a[i] + (b[i] - a[i]) * u for i in range(4)); card = n1 if u > 0.5 else n0; break
    else:
        if vt > KKEY[-1][0]: bx = box_of(KKEY[-1][1]); card = KKEY[-1][1]
    src = GSC2 if card.endswith("2") else GSC
    # fit box width into 1000 px, centred at y=820
    bw = bx[2] - bx[0]; sc = 1000 / bw
    img = Image.new("RGB", (W, H), (245, 246, 248))
    big = src.resize((int(src.size[0] * sc), int(src.size[1] * sc)), Image.BICUBIC)
    cx = (bx[0] + bx[2]) / 2 * sc; cy = (bx[1] + bx[3]) / 2 * sc
    img.paste(big, (int(W / 2 - cx), int(820 - cy)))
    d = ImageDraw.Draw(img)
    d.text((W / 2, 300), "Google Search Console", font=font(54), fill=(60, 64, 67), anchor="mm")
    d.text((W / 2, 370), "my second rank & rent site" if src is GSC2 else "one of my real rank & rent sites", font=font(40), fill=(120, 124, 130), anchor="mm")
    return img

# ---------------- captions ----------------
words = json.load(open(os.path.join(HERE, "words_b.json" if VER == "b" else "words.json")))
words = [[w, S(a), S(b)] for w, a, b in words if w]

FORCE = {"called", "city", "it", "remodeler"}   # break after these words
HOLD = {"rank", "and", "its", "own", "for", "cost", "600", "of", "the"}   # never break after these
chunks, cur = [], []
for w in words:
    cur.append(w)
    if (w[0] in FORCE) or (w[0] not in HOLD and (len(cur) >= 3 or w[0][-1] in ".?,!" or (len(cur) >= 2 and len(" ".join(x[0] for x in cur)) > 16))):
        chunks.append(cur); cur = []
if cur: chunks.append(cur)
for i, c in enumerate(chunks):
    c_end = chunks[i + 1][0][1] if i + 1 < len(chunks) else c[-1][2] + 0.6
    chunks[i] = {"words": c, "a": c[0][1] - 0.04, "b": min(c_end, c[-1][2] + 0.5)}
KEY = {"WEBSITE", "NOT.", "HAMMER.", "TWO", "KITCHEN", "REMODELING.", "RENO.", "PAGE.", "PERMITS.", "CENSUS", "CALCULATOR.",
       "NO", "CONTRACTOR?", "GOOGLE,", "FORM.", "REAL", "RENT", "RANK", "FIFTY", "MILLION", "600", "CLICKS.", "FOUR.", "SLOW.", "NICHE", "CITY."}

def draw_caption(img, t):
    for c in chunks:
        if c["a"] <= t < c["b"]:
            d = ImageDraw.Draw(img)
            toks = [w[0].upper().strip(".,?!") if w[0] not in ("600",) else "600" for w in c["words"]]
            raw = [w[0].upper() for w in c["words"]]
            p = ease((t - c["a"]) / 0.12); sz = 92 * (0.85 + 0.15 * p)
            f = font(sz); sp = d.textlength(" ", font=f)
            ws = [d.textlength(x, font=f) for x in toks]; tw = sum(ws) + sp * (len(ws) - 1)
            if tw > W - 100:
                sz *= (W - 100) / tw; f = font(sz); sp = d.textlength(" ", font=f); ws = [d.textlength(x, font=f) for x in toks]; tw = sum(ws) + sp * (len(ws) - 1)
            x = W / 2 - tw / 2; y = 1290
            for (wd, a, b), tok, r, wv in zip(c["words"], toks, raw, ws):
                active = a - 0.03 <= t
                col = (255, 214, 64) if (r in KEY and active) else (255, 255, 255)
                if not active: col = (255, 255, 255)
                d.text((x, y), tok, font=f, fill=col, anchor="lm", stroke_width=max(6, int(sz * 0.11)), stroke_fill=(0, 0, 0))
                x += wv + sp
            return

def native_box(img, t, a, b, text, y, size=58):
    """White rounded text box like native IG/TikTok text."""
    if not (a <= t < b): return
    p = ease((t - a) / 0.18); d = ImageDraw.Draw(img); f = font(size * (0.9 + 0.1 * p))
    lines = text.split("\n"); lw = [d.textlength(l, font=f) for l in lines]; lh = size * 1.25
    bw = max(lw) + 60; bh = lh * len(lines) + 34
    d.rounded_rectangle((W / 2 - bw / 2, y - bh / 2, W / 2 + bw / 2, y + bh / 2), radius=26, fill=(255, 255, 255))
    for i, l in enumerate(lines):
        d.text((W / 2, y - bh / 2 + 17 + lh * (i + 0.5)), l, font=f, fill=(15, 15, 15), anchor="mm")

BOXES = [  # (voice a, voice b, text, y)
    (0.0, 4.24, "This isn't a contractor's\nwebsite.", 1075),
    (25.52, 28.26, "Lead  >  real local remodeler", 330),
    (28.26, 30.0, "Remodeler pays rent\nfor the site", 330),
] + ([(43.55, 99, "Comment a niche + a city", 330)] if VER == "b" else [
    (40.8, 43.3, "Average position: page 4", 1110),
    (43.36, 99, "Comment a niche + a city", 330),
])

# ---------------- render ----------------
def reader(path):
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    last = None
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        last = Image.frombytes("RGB", (W, H), b); yield last
    while True: yield last

tmp = tempfile.mkdtemp(prefix="real01_")
vid = os.path.join(tmp, "v.mp4")
enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", vid], stdin=subprocess.PIPE)
N = int(math.ceil((DUR + 0.2) * FPS)); readers = {}; si = 0
cuts = [s["a"] for s in shots[1:]]
for i in range(N):
    t = i / FPS; vt = t * TEMPO
    while si + 1 < len(shots) and t >= shots[si + 1]["a"]: si += 1
    s = shots[si]
    if s["id"] == "K": img = gsc_frame(vt)
    else:
        if s["id"] not in readers: readers[s["id"]] = reader(os.path.join(HERE, CLIPS.get(s["id"], "clips"), s["id"] + ".mp4"))
        img = next(readers[s["id"]]).copy()
        sc, cx, cy = zoom_at(s["id"], vt)
        since = t - s["a"]
        if since < 0.15 and si > 0: sc *= 1 + 0.06 * (1 - since / 0.15)   # cut punch
        img = apply_zoom(img, sc, cx, cy)
    for a, b, txt, y in BOXES: native_box(img, vt, a, b, txt, y)
    draw_caption(img, t)
    enc.stdin.write(img.tobytes())
enc.stdin.close(); enc.wait()

# ---------------- audio ----------------
mus = os.path.join(tmp, "music.wav")
json.dump({"total": DUR + 1.0, "cuts": cuts, "flip": S(21.6)}, open(os.path.join(tmp, "timing.json"), "w"))
r = subprocess.run([sys.executable, os.path.join(KIT, "sbr_music.py")], cwd=tmp, env={**os.environ, "OUT": mus, "DUR": str(DUR + 2)}, capture_output=True, text=True)
has_music = os.path.exists(mus)
if has_music:
    fc = (f"[1:a]atempo={TEMPO},adelay=60|60,volume=1.0[voc];[voc]asplit=2[v1][sc];"
          f"[2:a]volume=0.32[m];[m][sc]sidechaincompress=threshold=0.03:ratio=5:attack=30:release=400[duck];"
          f"[v1][duck]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.92[a]")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-i", VOICE, "-i", mus, "-filter_complex", fc, "-map", "0:v", "-map", "[a]"]
else:
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-i", VOICE, "-filter_complex", f"[1:a]atempo={TEMPO}[a]", "-map", "0:v", "-map", "[a]"]
subprocess.run(cmd + ["-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", OUT], check=True)
up = OUT.replace(".mp4", "_upload.mp4")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", OUT, "-vf", "scale=720:1280", "-c:v", "libx264", "-b:v", "1300k", "-maxrate", "1500k", "-bufsize", "3000k",
                "-c:a", "aac", "-b:a", "128k", up], check=True)
print("OK", round(DUR, 2), "s ->", OUT, "| music:", has_music, r.stderr[-200:] if not has_music else "")
