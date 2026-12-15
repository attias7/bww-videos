#!/usr/bin/env python3
"""Generic 'real footage' Reel compositor.  python3 reel.py job.json
Job keys: voice, words, tempo, out, clips (dir), timeline [{t0,t1,type:clip|split|grid, clip|clips, labels, zoom}],
boxes [[a,b,text,y]], badges [[a,b,text]], taps [[t,x,y]], key [WORDS], force, hold, caption_y, flip, music_vol.
All times are voice seconds (before tempo)."""
import json, os, subprocess, math, sys, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter

JOB = os.path.abspath(sys.argv[1]); JD = os.path.dirname(JOB); J = json.load(open(JOB))
HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.join(HERE, "..", "..", "sbr", "kit"); FB = os.path.join(HERE, "..", "..", "kit", "fonts", "Poppins-Bold.ttf")
W, H, FPS = 1080, 1920, 30
TEMPO = J.get("tempo", 1.1); P = lambda p: os.path.join(JD, p)
CL = P(J.get("clips", "clips")); OUT = P(J["out"]); os.makedirs(os.path.dirname(OUT), exist_ok=True)
REC = json.load(open(P(J["shots"])))["shots"]; CT0 = {s["id"]: s["t0"] for s in REC}
def S(t): return t / TEMPO
_fc = {}
def font(sz):
    sz = max(8, int(sz))
    if sz not in _fc: _fc[sz] = ImageFont.truetype(FB, sz)
    return _fc[sz]
def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def eio(x): x = max(0, min(1, x)); return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2

class Clip:
    def __init__(s, cid):
        s.p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", os.path.join(CL, cid + ".mp4"), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        s.i = -1; s.last = None; s.t0 = CT0[cid]
    def at(s, vt):
        idx = max(0, int(round((vt - s.t0) / TEMPO * FPS)))
        while s.i < idx:
            b = s.p.stdout.read(W * H * 3)
            if len(b) < W * H * 3: break
            s.i += 1; s.last = b
        return Image.frombytes("RGB", (W, H), s.last)
CLIPS = {}
def clip(cid, vt):
    if cid not in CLIPS: CLIPS[cid] = Clip(cid)
    return CLIPS[cid].at(vt)

def zoom_at(k, vt):
    if not k: return 1.0, .5, .5
    if vt <= k[0][0]: return tuple(k[0][1:])
    for (t0, *a), (t1, *b) in zip(k, k[1:]):
        if vt <= t1:
            u = eio((vt - t0) / max(1e-6, t1 - t0)); return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))
    return tuple(k[-1][1:])
def apply_zoom(img, s, cx, cy):
    if abs(s - 1) < 1e-3: return img
    cw, ch = W / s, H / s
    x0 = min(max(cx * W - cw / 2, 0), W - cw); y0 = min(max(cy * H - ch / 2, 0), H - ch)
    return img.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))

BG = tuple(J.get("bg", [18, 20, 26]))
def phone(img, w, radius=26):
    h = int(w * H / W); im = img.resize((w, h), Image.BILINEAR)
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), radius=radius, fill=255)
    return im, m
def pill(d, cx, cy, text, size, fill=(255, 214, 64), fg=(15, 15, 15)):
    f = font(size); tw = d.textlength(text, font=f); pw, ph = tw + size * 0.9, size * 1.35
    d.rounded_rectangle((cx - pw / 2, cy - ph / 2, cx + pw / 2, cy + ph / 2), radius=ph / 2, fill=fill)
    d.text((cx, cy), text, font=f, fill=fg, anchor="mm")

def frame(seg, vt):
    t = seg["type"]
    if t == "clip":
        img = clip(seg["clip"], vt).copy()
        sc, cx, cy = zoom_at(seg.get("zoom"), vt)
        since = S(vt) - S(seg["t0"])
        if since < 0.15 and seg.get("punch", True): sc *= 1 + 0.06 * (1 - since / 0.15)
        return apply_zoom(img, sc, cx, cy)
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    if t == "split":
        pw = 510; ph = int(pw * H / W); y = seg.get("y", 430)
        for i, cid in enumerate(seg["clips"]):
            im, m = phone(clip(cid, vt), pw); x = 20 + i * (pw + 20)
            img.paste(im, (x, y), m)
            if seg.get("labels"): pill(d, x + pw / 2, y - 70, seg["labels"][i], 70)
    elif t == "grid":
        cols = seg.get("cols", 4); n = len(seg["clips"]); rows = math.ceil(n / cols)
        gap = 16; pw = int((W - gap * (cols + 1)) / cols); ph = int(pw * H / W); y0 = seg.get("y", 330)
        for i, cid in enumerate(seg["clips"]):
            r, c = divmod(i, cols); x = gap + c * (pw + gap); y = y0 + r * (ph + gap + 30)
            im, m = phone(clip(cid, vt), pw, 18); img.paste(im, (x, y), m)
            if seg.get("labels"): pill(d, x + pw / 2, y + ph + 2, seg["labels"][i], 40)
    return img

# ---------------- captions ----------------
words = [[w, S(a), S(b)] for w, a, b in json.load(open(P(J["words"])))]
FORCE = set(J.get("force", [])); HOLD = set(J.get("hold", ["a", "the", "and", "of", "to", "for", "your"]))
chunks, cur = [], []
for w in words:
    cur.append(w)
    if (w[0] in FORCE) or (w[0] not in HOLD and (len(cur) >= 3 or w[0][-1] in ".?,!" or (len(cur) >= 2 and len(" ".join(x[0] for x in cur)) > 16))):
        chunks.append(cur); cur = []
if cur: chunks.append(cur)
for i, c in enumerate(chunks):
    c_end = chunks[i + 1][0][1] if i + 1 < len(chunks) else c[-1][2] + 0.6
    chunks[i] = {"words": c, "a": c[0][1] - 0.04, "b": min(c_end, c[-1][2] + 0.5)}
KEY = set(J.get("key", [])); CY = J.get("caption_y", 1290)
def draw_caption(img, t):
    for c in chunks:
        if c["a"] <= t < c["b"]:
            d = ImageDraw.Draw(img)
            toks = [w[0].upper().strip(".,?!") for w in c["words"]]
            p = ease((t - c["a"]) / 0.12); sz = 92 * (0.85 + 0.15 * p)
            f = font(sz); sp = d.textlength(" ", font=f); ws = [d.textlength(x, font=f) for x in toks]; tw = sum(ws) + sp * (len(ws) - 1)
            if tw > W - 100:
                sz *= (W - 100) / tw; f = font(sz); sp = d.textlength(" ", font=f); ws = [d.textlength(x, font=f) for x in toks]; tw = sum(ws) + sp * (len(ws) - 1)
            x = W / 2 - tw / 2
            for (wd, a, b), tok, wv in zip(c["words"], toks, ws):
                col = (255, 214, 64) if (tok in KEY and a - 0.03 <= t) else (255, 255, 255)
                d.text((x, CY), tok, font=f, fill=col, anchor="lm", stroke_width=max(6, int(sz * 0.11)), stroke_fill=(0, 0, 0))
                x += wv + sp
            return
def native_box(img, t, a, b, text, y, size=58):
    if not (S(a) <= t < S(b)): return
    p = ease((t - S(a)) / 0.18); d = ImageDraw.Draw(img); f = font(size * (0.9 + 0.1 * p))
    lines = text.split("\n"); lw = [d.textlength(l, font=f) for l in lines]; lh = size * 1.25
    bw = max(lw) + 60; bh = lh * len(lines) + 34
    d.rounded_rectangle((W / 2 - bw / 2 + 6, y - bh / 2 + 9, W / 2 + bw / 2 + 6, y + bh / 2 + 9), radius=26, fill=(0, 0, 0))
    d.rounded_rectangle((W / 2 - bw / 2, y - bh / 2, W / 2 + bw / 2, y + bh / 2), radius=26, fill=(255, 255, 255), outline=(20, 20, 20), width=4)
    for i, l in enumerate(lines): d.text((W / 2, y - bh / 2 + 17 + lh * (i + 0.5)), l, font=f, fill=(15, 15, 15), anchor="mm")
def badge(img, t, a, b, text):
    if not (S(a) <= t < S(b)): return
    p = ease((t - S(a)) / 0.2); d = ImageDraw.Draw(img); r = 95 * (0.6 + 0.4 * p)
    cx, cy = 150, 330
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 214, 64), outline=(0, 0, 0), width=8)
    d.text((cx, cy + 4), text, font=font(r * 1.2), fill=(15, 15, 15), anchor="mm")
def tap(img, t, at, x, y):
    u = (t - S(at)) / 0.6
    if not (0 <= u <= 1): return
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    r = 40 + 70 * ease(u); a = int(200 * (1 - u))
    d.ellipse((x - r, y - r, x + r, y + r), outline=(255, 255, 255, a), width=10)
    d.ellipse((x - 34, y - 34, x + 34, y + 34), fill=(255, 255, 255, int(150 * (1 - u))))
    img.paste(ov, (0, 0), ov)

# ---------------- render ----------------
TL = J["timeline"]; DUR = S(TL[-1]["t1"])
tmp = tempfile.mkdtemp(prefix="reel_"); vid = os.path.join(tmp, "v.mp4")
enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", vid], stdin=subprocess.PIPE)
N = int(math.ceil(DUR * FPS)); si = 0
for i in range(N):
    t = i / FPS; vt = t * TEMPO
    while si + 1 < len(TL) and vt >= TL[si + 1]["t0"]: si += 1
    img = frame(TL[si], vt)
    for a, b, txt in J.get("badges", []): badge(img, t, a, b, txt)
    for at, x, y in J.get("taps", []): tap(img, t, at, x, y)
    for bx in J.get("boxes", []): native_box(img, t, *bx)
    draw_caption(img, t)
    enc.stdin.write(img.tobytes())
enc.stdin.close(); enc.wait()
for c in CLIPS.values(): c.p.kill()

mus = os.path.join(tmp, "music.wav")
json.dump({"total": DUR + 1.0, "cuts": [S(s["t0"]) for s in TL[1:]], "flip": S(J.get("flip", TL[len(TL) // 2]["t0"]))}, open(os.path.join(tmp, "timing.json"), "w"))
r = subprocess.run([sys.executable, os.path.join(KIT, "sbr_music.py")], cwd=tmp, env={**os.environ, "OUT": mus, "DUR": str(DUR + 2)}, capture_output=True, text=True)
VOICE = P(J["voice"]); mv = J.get("music_vol", 0.32)
if os.path.exists(mus):
    fc = (f"[1:a]atempo={TEMPO},adelay=60|60[voc];[voc]asplit=2[v1][sc];[2:a]volume={mv}[m];"
          f"[m][sc]sidechaincompress=threshold=0.03:ratio=5:attack=30:release=400[duck];[v1][duck]amix=inputs=2:normalize=0:duration=longest,atrim=0:{DUR},alimiter=limit=0.92[a]")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-i", VOICE, "-i", mus, "-filter_complex", fc, "-map", "0:v", "-map", "[a]"]
else:
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-i", VOICE, "-filter_complex", f"[1:a]atempo={TEMPO}[a]", "-map", "0:v", "-map", "[a]"]
subprocess.run(cmd + ["-c:v", "copy", "-c:a", "aac", "-b:a", "192k", OUT], check=True)
print("OK", round(DUR, 2), "s ->", OUT, "| music:", os.path.exists(mus), "" if os.path.exists(mus) else r.stderr[-300:])
