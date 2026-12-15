#!/usr/bin/env python3
"""SetToRank Reel v2 renderer: footage/real screens underneath, word-by-word captions on top."""
import json, math, os, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
FD = "/usr/share/fonts/truetype/google-fonts"
FB, FM = f"{FD}/Poppins-Bold.ttf", f"{FD}/Poppins-Medium.ttf"
FX = f"{FD}/Poppins-ExtraBold.ttf" if os.path.exists(f"{FD}/Poppins-ExtraBold.ttf") else FB
_fc = {}
def font(p, s):
    k = (p, int(s))
    k = (p, max(6, int(s)))
    if k not in _fc: _fc[k] = ImageFont.truetype(p, k[1])
    return _fc[k]
Y = (255, 214, 64); R = (240, 72, 72); G = (70, 210, 120); WH = (255, 255, 255); BK = (12, 12, 14)
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def eb(x):
    x = clamp(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

T = json.load(open(sys.argv[1]))
L = T["lines"]; DUR = T["duration"]
ST = [l["start"] for l in L]; EN = [l["end"] for l in L]
CLIPS = sys.argv[2:5]
CAP = "/home/claude/v2/cap"
SITE = {k: Image.open(f"{CAP}/site_{i}.jpg").convert("RGB").crop((0, 0, 780, 801)) for k, i in
        [("hero", 1), ("cta", 0), ("form", 2), ("fields", 3), ("permits", 4), ("census", 5)]}
# remove the mouse cursor that sits near x~735,y~400 in the captures
for k, im in SITE.items():
    a = np.array(im); m = np.zeros(a.shape[:2], np.uint8); m[390:432, 728:756] = 255
    SITE[k] = Image.fromarray(cv2.inpaint(a, m, 5, cv2.INPAINT_TELEA))

# ---------- video sources ----------
class Clip:
    def __init__(self, path):
        cap = cv2.VideoCapture(path); fr = []
        while True:
            ok, f = cap.read()
            if not ok: break
            h, w = f.shape[:2]
            tw = int(h * 9 / 16)
            if tw <= w: f = f[:, (w - tw) // 2:(w - tw) // 2 + tw]
            else:
                th = int(w * 16 / 9); f = f[(h - th) // 2:(h - th) // 2 + th] if th <= h else f
            fr.append(cv2.resize(f, (720, 1280), interpolation=cv2.INTER_AREA))
        self.f = fr; self.fps = cap.get(cv2.CAP_PROP_FPS) or 24
    def at(self, t, speed=1.0, zoom=1.0, dark=0.0, blur=0):
        i = int(clamp(t * speed * self.fps, 0, len(self.f) - 1))
        f = self.f[i]
        if zoom != 1.0:
            h, w = f.shape[:2]; cw, ch = int(w / zoom), int(h / zoom)
            f = f[(h - ch) // 2:(h - ch) // 2 + ch, (w - cw) // 2:(w - cw) // 2 + cw]
        f = cv2.resize(f, (W, H), interpolation=cv2.INTER_LINEAR)
        if blur: f = cv2.GaussianBlur(f, (0, 0), blur)
        if dark: f = cv2.convertScaleAbs(f, alpha=1 - dark)
        return Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))
C1, C2, C3 = (Clip(p) for p in CLIPS)
print("clip frames", len(C1.f), len(C2.f), len(C3.f), C1.fps, file=sys.stderr)

def bg_blur(t, clip=None):
    clip = clip or C2
    return clip.at(t % 4.5, zoom=1.1, dark=0.55, blur=18)

def shadow_card(img, card, x, y, r=36):
    cw, ch = card.size
    sh = Image.new("RGBA", (cw + 120, ch + 120), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((60, 70, cw + 60, ch + 70), r, fill=(0, 0, 0, 170))
    sh = sh.filter(ImageFilter.GaussianBlur(28))
    img.paste(sh, (int(x - 60), int(y - 60)), sh)
    m = Image.new("L", card.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, cw, ch), r, fill=255)
    img.paste(card, (int(x), int(y)), m)

def site_card(img, key, t0, t, zoom_to=1.08, hl=None, w=960):
    """Real capture as a floating phone-screen card; slow push-in; optional highlight box (in capture px)."""
    p = eo((t - t0) / 0.35)
    src = SITE[key]; z = 1 + (zoom_to - 1) * clamp((t - t0) / 3.0)
    sw = int(780 / z); sh = int(801 / z); ox = (780 - sw) // 2; oy = (801 - sh) // 2
    crop = src.crop((ox, oy, ox + sw, oy + sh)).resize((w, int(w * 801 / 780)), Image.LANCZOS)
    k = w / sw
    d = ImageDraw.Draw(crop)
    if hl and t > t0 + hl[4]:
        a = eo((t - t0 - hl[4]) / 0.3)
        x0, y0, x1, y1 = [(v - o) * k for v, o in zip(hl[:4], (ox, oy, ox, oy))]
        pad = 14 * (1 - a) + 6
        d.rounded_rectangle((x0 - pad, y0 - pad, x1 + pad, y1 + pad), 18, outline=Y, width=9)
    y = 250 + (1 - p) * 220
    shadow_card(img, crop, (W - w) / 2, y)

def label(img, text, t, t0, y=150, fill=(255, 255, 255), color=BK, size=34):
    p = eo((t - t0) / 0.3)
    if p <= 0: return
    d = ImageDraw.Draw(img); f = font(FB, size); tw = d.textlength(text, font=f)
    x = W / 2 - tw / 2; yy = y - (1 - p) * 30
    d.rounded_rectangle((x - 26, yy - 30, x + tw + 26, yy + 30), 30, fill=fill)
    d.text((W / 2, yy), text, font=f, fill=color, anchor="mm")

def big(img, lines, t, t0, y, size=118, gap=None):
    """lines: [[(word,color),...],...] pop in one line after another, heavy stroke for footage."""
    d = ImageDraw.Draw(img); gap = gap or size * 1.12
    for i, segs in enumerate(lines):
        p = (t - t0 - i * 0.18) / 0.28
        if p <= 0: continue
        s = size * (0.7 + 0.3 * eb(p)); f = font(FX, s)
        tw = sum(d.textlength(w, font=f) for w, _ in segs)
        if tw > W - 90:
            s *= (W - 90) / tw; f = font(FX, s); tw = sum(d.textlength(w, font=f) for w, _ in segs)
        x = W / 2 - tw / 2
        for w, c in segs:
            d.text((x, y + i * gap), w, font=f, fill=c, anchor="lm", stroke_width=int(s * 0.09), stroke_fill=BK)
            x += d.textlength(w, font=f)

def chip(img, text, t, t0, x, y, fill, color=WH, size=52, strike_t=None):
    p = eb((t - t0) / 0.3)
    if p <= 0: return
    d = ImageDraw.Draw(img); f = font(FB, size * p); tw = d.textlength(text, font=f)
    d.rounded_rectangle((x - tw / 2 - 34, y - 52 * p, x + tw / 2 + 34, y + 52 * p), 30, fill=fill)
    d.text((x, y), text, font=f, fill=color, anchor="mm")
    if strike_t is not None and t > strike_t:
        k = eo((t - strike_t) / 0.2)
        d.line((x - tw / 2 - 40, y, x - tw / 2 - 40 + (tw + 80) * k, y), fill=R, width=12)

# ---------- illustrative Google phone (clearly a generic mockup, no real businesses) ----------
def google_ui(img, t, t0, query, results=None, tap_t=None):
    p = eo((t - t0) / 0.35)
    if p <= 0: return
    pw, ph = 860, 1180; px = (W - pw) // 2; py = 220 + (1 - p) * 250
    card = Image.new("RGB", (pw, ph), (255, 255, 255)); d = ImageDraw.Draw(card)
    gx = pw / 2 - 150
    for ch, c in zip("Google", [(66, 133, 244), (234, 67, 53), (251, 188, 5), (66, 133, 244), (52, 168, 83), (234, 67, 53)]):
        d.text((gx, 120), ch, font=font(FB, 86), fill=c, anchor="lm"); gx += d.textlength(ch, font=font(FB, 86))
    d.rounded_rectangle((50, 210, pw - 50, 310), 50, fill=(255, 255, 255), outline=(220, 220, 225), width=3)
    n = int(clamp((t - t0 - 0.5) / 1.4) * len(query))
    cur = "|" if int(t * 3) % 2 == 0 and n < len(query) else ""
    d.text((100, 260), query[:n] + cur, font=font(FM, 44), fill=(32, 33, 36), anchor="lm")
    if results:
        for i, (dom, title, sub, tag) in enumerate(results):
            q = eo((t - t0 - 2.0 - i * 0.15) / 0.3)
            if q <= 0: continue
            y = 370 + i * 300 + (1 - q) * 40
            hl = i == 0
            d.rounded_rectangle((40, y, pw - 40, y + 260), 24, fill=(255, 248, 214) if hl else (255, 255, 255),
                                outline=Y if hl else (232, 232, 236), width=7 if hl else 2)
            d.text((80, y + 55), dom, font=font(FM, 32), fill=(32, 120, 60), anchor="lm")
            d.text((80, y + 115), title, font=font(FB, 42), fill=(26, 13, 171), anchor="lm")
            d.text((80, y + 175), sub, font=font(FM, 34), fill=(95, 99, 104), anchor="lm")
            if tag: d.text((pw - 80, y + 55), tag, font=font(FB, 28), fill=(95, 99, 104), anchor="rm")
        if tap_t and t > tap_t:
            k = (t - tap_t) / 0.5
            if k < 1:
                r = 40 + 60 * k
                d.ellipse((pw / 2 - r, 500 - r, pw / 2 + r, 500 + r), outline=(80, 80, 90), width=int(10 * (1 - k)) + 1)
    shadow_card(img, card, px, py, r=48)

def cards_stack(img, t, t0, bury_t):
    d0 = ImageDraw.Draw(img)
    names = ["Plumber in Town A", "Plumber in Town B", "Plumber in Town C", "Plumber in Town D", "... x 100 copies"]
    for i, nm in enumerate(names):
        p = eo((t - t0 - i * 0.22) / 0.3)
        if p <= 0: continue
        cw, ch = 820, 190
        card = Image.new("RGB", (cw, ch), (250, 250, 248)); d = ImageDraw.Draw(card)
        d.rectangle((0, 0, cw, 46), fill=(232, 233, 236))
        d.text((34, 110), nm, font=font(FB, 50), fill=(30, 30, 40), anchor="lm")
        d.rounded_rectangle((34, 150, 560, 166), 8, fill=(215, 217, 224))
        if t > bury_t:
            g = clamp((t - bury_t) / 0.6)
            card = Image.blend(card, card.convert("L").convert("RGB"), g)
            card = Image.blend(card, Image.new("RGB", card.size, (60, 60, 64)), 0.45 * g)
        x = (W - cw) / 2 + (i - 2) * 14; y = 330 + i * 150 + (1 - p) * 120
        shadow_card(img, card, x, y, r=24)
    if t > bury_t + 0.2:
        k = eb((t - bury_t - 0.2) / 0.35)
        st = Image.new("RGBA", (760, 200), (0, 0, 0, 0)); ds = ImageDraw.Draw(st)
        ds.rounded_rectangle((10, 10, 750, 190), 24, outline=R, width=14)
        ds.text((380, 100), "BURIED", font=font(FX, 120), fill=R, anchor="mm")
        st = st.rotate(-10, expand=True, resample=Image.BICUBIC)
        sz = (int(st.width * (1.6 - 0.6 * k)), int(st.height * (1.6 - 0.6 * k)))
        st = st.resize(sz)
        img.paste(st, (int(W / 2 - sz[0] / 2), int(700 - sz[1] / 2)), st)

def months(img, t, t0):
    d = ImageDraw.Draw(img)
    for i, lab in enumerate(["MONTH 1", "MONTH 2", "MONTH 3"]):
        p = eb((t - t0 - i * 0.45) / 0.3)
        if p <= 0: continue
        x = W / 2 + (i - 1) * 300; y = 820
        d.rounded_rectangle((x - 130 * p, y - 120 * p, x + 130 * p, y + 120 * p), 24, fill=(248, 248, 244))
        d.rounded_rectangle((x - 130 * p, y - 120 * p, x + 130 * p, y - 50 * p), 24, fill=R)
        d.rectangle((x - 130 * p, y - 80 * p, x + 130 * p, y - 50 * p), fill=R)
        d.text((x, y + 30 * p), lab.split()[1], font=font(FX, 110 * p), fill=(30, 30, 30), anchor="mm")
        d.text((x, y - 85 * p), "MONTH", font=font(FB, 30 * p), fill=WH, anchor="mm")

def wheel(img, t, t0):
    p = eo((t - t0) / 0.4)
    if p <= 0: return
    niches = ["Septic", "Tree removal", "Garage doors", "Gutters", "Water heaters", "Stump grinding", "Roof repair", "Pest control"]
    cols = [(255, 214, 64), (70, 210, 120), (80, 150, 255), (240, 72, 72)]
    R0 = 400; cx, cy = W / 2, 1000
    ang = 900 * eo((t - t0) / 3.5)
    wimg = Image.new("RGBA", (2 * R0 + 20, 2 * R0 + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(wimg)
    n = len(niches); c0 = R0 + 10
    for i, nm in enumerate(niches):
        a0 = i * 360 / n
        d.pieslice((10, 10, 2 * R0 + 10, 2 * R0 + 10), a0, a0 + 360 / n, fill=cols[i % 4], outline=BK, width=6)
    for i, nm in enumerate(niches):
        am = math.radians(i * 360 / n + 180 / n)
        tx = Image.new("RGBA", (360, 70), (0, 0, 0, 0))
        ImageDraw.Draw(tx).text((350, 35), nm, font=font(FB, 40), fill=BK, anchor="rm")
        tx = tx.rotate(-math.degrees(am), expand=True, resample=Image.BICUBIC)
        rx = c0 + math.cos(am) * 200; ry = c0 + math.sin(am) * 200
        wimg.paste(tx, (int(rx - tx.width / 2), int(ry - tx.height / 2)), tx)
    d.ellipse((c0 - 60, c0 - 60, c0 + 60, c0 + 60), fill=BK)
    wimg = wimg.rotate(-ang, resample=Image.BICUBIC)
    s = 0.6 + 0.4 * p; wimg = wimg.resize((int(wimg.width * s), int(wimg.height * s)))
    img.paste(wimg, (int(cx - wimg.width / 2), int(cy - wimg.height / 2)), wimg)
    dd = ImageDraw.Draw(img)
    dd.polygon([(cx - 40, cy - R0 * s - 40), (cx + 40, cy - R0 * s - 40), (cx, cy - R0 * s + 40)], fill=WH, outline=BK)

# ---------- captions ----------
CHUNKS = []
for l in L:
    words = l["text"].replace("…", "").split()
    groups, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) == 3 or w.endswith((".", ",", "?", ":")): groups.append(cur); cur = []
    if cur: groups.append(cur)
    tot = sum(len(w) + 2 for w in words); t = l["start"]; span = l["end"] - l["start"]
    for g in groups:
        ws = []
        for w in g:
            dt = span * (len(w) + 2) / tot; ws.append((w, t, t + dt)); t += dt
        CHUNKS.append(ws)
NO_CAP = [(0, 2.6), (24.3, 27.3)]   # big headline already says it
def captions(img, t):
    if any(a <= t < b for a, b in NO_CAP): return
    ch = None
    for c in CHUNKS:
        if c[0][1] - 0.05 <= t < c[-1][2] + 0.25: ch = c
    if not ch: return
    d = ImageDraw.Draw(img); s0 = 84
    p = eb((t - ch[0][1] + 0.05) / 0.18); s = s0 * (0.85 + 0.15 * p); f = font(FX, s)
    txt = [w.upper().strip(",") for w, _, _ in ch]
    sp = d.textlength(" ", font=f); tw = sum(d.textlength(w, font=f) for w in txt) + sp * (len(txt) - 1)
    if tw > W - 100:
        s *= (W - 100) / tw; f = font(FX, s); sp = d.textlength(" ", font=f)
        tw = sum(d.textlength(w, font=f) for w in txt) + sp * (len(txt) - 1)
    x = W / 2 - tw / 2; y = 1560
    for (w, a, b), tx in zip(ch, txt):
        col = Y if a <= t < b + 0.05 else WH
        d.text((x, y), tx, font=f, fill=col, anchor="lm", stroke_width=10, stroke_fill=BK)
        x += d.textlength(tx, font=f) + sp

# ---------- timeline ----------
def frame(t):
    if t < ST[1] - 0.2:                                  # hook: burst pipe
        img = C1.at(t, zoom=1.0 + 0.06 * t)
        big(img, [[("PLUMBERS WILL", WH)], [("PAY YOU", WH)], [("EVERY MONTH", Y)], [("FOR THIS", WH)]], t, -0.25, 420, size=124)
    elif t < ST[2] - 0.2:                                # not ads / course / app
        img = C1.at(t, zoom=1.15, dark=0.45, blur=6)
        for i, (w, dt) in enumerate([("ADS", 0.15), ("A COURSE", 0.75), ("AN APP", 1.35)]):
            chip(img, w, t, ST[1] + dt, W / 2, 560 + i * 170, (35, 36, 44), WH, 64, strike_t=ST[1] + dt + 0.35)
    elif t < ST[4] - 0.2:                                # what are they paying for / 2am
        img = C2.at(t - ST[2], speed=0.62, zoom=1.04 + 0.02 * (t - ST[2]))
        if t >= ST[3] - 0.15:
            d = ImageDraw.Draw(img)
            if int(t * 2) % 2 == 0: d.ellipse((80, 278, 124, 322), fill=(255, 60, 60))
            d.text((145, 300), "REC  2:13 AM", font=font(FB, 54), fill=WH, anchor="lm", stroke_width=4, stroke_fill=BK)
    elif t < ST[6] - 0.2:                                # google search + results (illustrative)
        img = bg_blur(t - ST[4])
        google_ui(img, t, ST[4], "emergency plumber",
                  results=None if t < ST[5] - 0.2 else [
                      ("smalltown-plumbing.example", "24/7 Emergency Plumber", "Local · Call now", "LOCAL SITE"),
                      ("directory.example", "Top 10 Plumbers Near You", "Directory listing", ""),
                      ("leads.example", "Compare Plumbing Quotes", "Lead marketplace", "")],
                  tap_t=ST[5] + 1.4)
        label(img, "illustration", t, ST[4], y=1500, fill=(40, 40, 46), color=(190, 190, 198), size=26)
    elif t < ST[8] - 0.2:                                # real site built with SetToRank
        img = bg_blur(t, C1)
        if t < ST[7] - 0.1: site_card(img, "hero", ST[6] - 0.2, t, zoom_to=1.06)
        else: site_card(img, "cta", ST[7] - 0.1, t, zoom_to=1.12, hl=(40, 495, 422, 604, 0.5))
        label(img, "REAL SITE · BUILT WITH SETTORANK", t, ST[6] - 0.1, y=170, fill=Y)
    elif t < ST[11] - 0.2:                               # plumber van / rank & rent
        img = C3.at(t - ST[8], speed=0.85, zoom=1.05, dark=0.0 if t < ST[9] - 0.2 else 0.5, blur=0 if t < ST[9] - 0.2 else 8)
        if t < ST[9] - 0.2:
            chip(img, "📞  NEW CALL" if False else "INCOMING CALL", t, ST[8] + 0.3, W / 2, 380, G, BK, 52)
        else:
            big(img, [[("IT'S CALLED", WH)], [("RANK & RENT", Y)]], t, ST[9] - 0.15, 620, size=130)
            if t > ST[10] - 0.1: chip(img, "but here's the catch", t, ST[10] - 0.1, W / 2, 1000, R, WH, 60)
    elif t < ST[13] - 0.2:                               # nobody finds it / months
        img = bg_blur(t, C1)
        g = clamp((t - ST[11] - 0.4) / 1.2)
        tmp = Image.new("RGB", (W, H)); site_card(tmp, "form", ST[11] - 0.2, t, zoom_to=1.02)
        img = bg_blur(t, C1); site_card(img, "form", ST[11] - 0.2, t, zoom_to=1.02)
        if g > 0:
            gr = img.convert("L").convert("RGB"); img = Image.blend(img, Image.blend(gr, Image.new("RGB", (W, H), (20, 20, 24)), 0.35), g)
        if t > ST[11] + 0.6: chip(img, "0 visitors", t, ST[11] + 0.6, W / 2, 330, R, WH, 60)
        if t > ST[12] - 0.2: months(img, t, ST[12] + 0.6)
    elif t < ST[14] - 0.2:                               # the real question
        img = bg_blur(t, C2)
        big(img, [[("CAN YOU BUILD", WH)], [("A SITE GOOGLE", WH)], [("ACTUALLY WANTS?", Y)]], t, ST[13] + 1.4, 560, size=104)
    elif t < ST[16] - 0.2:                               # thin pages buried
        img = bg_blur(t, C1)
        cards_stack(img, t, ST[14] - 0.1, ST[15] + 0.5)
    elif t < ST[17] - 0.2:                               # real local info (real captures)
        img = bg_blur(t, C2)
        if t < ST[16] + 2.6: site_card(img, "census", ST[16] - 0.2, t, zoom_to=1.05, hl=(36, 300, 716, 452, 0.7))
        else: site_card(img, "permits", ST[16] + 2.6, t, zoom_to=1.06, hl=(40, 395, 560, 492, 0.4))
        label(img, "REAL LOCAL DATA · SAME SETTORANK SITE", t, ST[16] - 0.1, y=170, fill=G)
    else:                                                # next episode: wheel
        img = Image.new("RGB", (W, H), (16, 17, 22))
        img = Image.blend(img, bg_blur(t, C3), 0.6)
        wheel(img, t, ST[17])
        big(img, [[("NEXT:", (200, 200, 206))], [("A WHEEL PICKS", WH)], [("NICHE + CITY", Y)]], t, ST[17] + 0.1, 250, size=92)
        label(img, "BUILT LIVE · EP. 2", t, ST[17] + 1.5, y=1720, fill=G)
    captions(img, t)
    d = ImageDraw.Draw(img)                                # progress bar
    d.rectangle((0, H - 14, W * t / DUR, H), fill=Y)
    return img

if __name__ == "__main__":
    mode = os.environ.get("MODE", "full")
    if mode == "stills":
        ts = [float(x) for x in os.environ["TS"].split(",")]
        ims = [frame(t).resize((360, 640)) for t in ts]
        m = Image.new("RGB", (360 * len(ims), 640))
        for i, im in enumerate(ims): m.paste(im, (i * 360, 0))
        m.save(os.environ.get("OUT", "/tmp/stills.jpg"), quality=88); sys.exit()
    out = os.environ["OUT"]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    n = int(DUR * FPS)
    for i in range(n):
        p.stdin.write(frame(i / FPS).tobytes())
        if i % 150 == 0: print(i, n, file=sys.stderr)
    p.stdin.close(); p.wait()
