#!/usr/bin/env python3
"""SetToRank 'Niche Roulette' Ep.2 — Pest control, Bend OR. Real screens, word-synced captions."""
import json, math, os, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
FD = "/usr/share/fonts/truetype/google-fonts"
FB, FM = f"{FD}/Poppins-Bold.ttf", f"{FD}/Poppins-Medium.ttf"
FX = f"{FD}/Poppins-ExtraBold.ttf" if os.path.exists(f"{FD}/Poppins-ExtraBold.ttf") else FB
_fc = {}
def font(p, s):
    k = (p, max(6, int(s)))
    if k not in _fc: _fc[k] = ImageFont.truetype(p, k[1])
    return _fc[k]
Y = (255, 214, 64); R = (240, 72, 72); G = (70, 210, 120); WH = (255, 255, 255); BK = (12, 12, 14); PU = (124, 77, 255)
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def eio(x): x = clamp(x); return 3 * x * x - 2 * x * x * x
def eb(x):
    x = clamp(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

D = "/home/claude/v2/ep2/"
WORDS = json.load(open("/home/claude/v2/ep2a/words.json"))
DUR = round(WORDS[-1][2] + 0.9, 2)
def wt(i): return WORDS[i][1]
def find(word, after=0):
    for i in range(after, len(WORDS)):
        if WORDS[i][0].lower().strip(".,?:!").startswith(word.lower()): return i
    raise KeyError(word)
# key times (sped-up seconds)
i_pest = find("Pest"); i_bend = find("Bend"); i_never = find("I've"); i_so = find("So"); i_and = find("And", i_so); i_local = find("Local")
i_orkin = find("Orkin"); i_so2 = find("So", i_orkin); i_but = find("But"); i_timer = find("Timer's"); i_pest2 = find("Pest", i_timer)
i_finds = find("finds"); i_then = find("Then"); i_eight = find("Eighteen"); i_hit = find("hit"); i_one = find("One"); i_done = find("done")
i_oregon = find("Oregon", i_done); i_who = find("Who", i_done); i_and2 = find("And", i_who); i_but2 = find("But", i_and2); i_a = find("A", i_but2)
i_andb = find("And", i_a); i_next = find("Next", i_andb)
T = {k: wt(v) for k, v in dict(pest=i_pest, bend=i_bend, never=i_never, so=i_so, packed=i_and, local=i_local, orkin=i_orkin, q=i_so2,
                                  but=i_but, timer=i_timer, pest2=i_pest2, finds=i_finds, then=i_then, eight=i_eight, hit=i_hit, one=i_one,
                                  done=i_done, oregon=i_oregon, who=i_who, check=i_and2, honest=i_but2, built=i_a, crowded=i_andb, next=i_next).items()}
print({k: round(v, 2) for k, v in T.items()}, file=sys.stderr)

def load(name): return Image.open(D + name).convert("RGB")
IM = {n: load(n + ".jpg") for n in ["serp", "s2_filled", "s3_services", "s4_cities", "s6_review", "s6_buildbtn", "b0_research", "b1_photos",
                                     "b2_checking", "b3_quality", "m_hero", "m_cta", "m_services", "m_costs", "m_license", "m_near"]}
# clean SERP: paint over SEO-extension badge rows
s = IM["serp"]; d = ImageDraw.Draw(s)
for y0, y1 in [(463, 514), (681, 732)]: d.rectangle((195, y0, 540, y1), fill=(255, 255, 255))
d.rectangle((335, 272, 452, 310), fill=(255, 255, 255)); d.rectangle((700, 30, 1030, 100), fill=(255, 255, 255))
d.rounded_rectangle((165, 26, 1025, 78), 26, outline=(223, 225, 229), width=2); d.text((186, 52), "pest control bend or", font=font(FM, 22), fill=(32, 33, 36), anchor="lm")
# remove cursors from desktop & mobile captures (mobile cursor sits outside the 780px phone crop)
for k in ["s2_filled", "s3_services", "s4_cities", "s6_review", "s6_buildbtn", "b0_research", "b1_photos", "b2_checking", "b3_quality"]:
    a = np.array(IM[k]); g = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY)
    IM[k] = Image.fromarray(a)
for k in [k for k in IM if k.startswith("m_")]: IM[k] = IM[k].crop((0, 0, 780, 801))

def bg(t, k="serp"):
    b = IM[k].resize((W, int(W * IM[k].height / IM[k].width)))
    c = Image.new("RGB", (W, H), (18, 19, 24)); c.paste(b.resize((int(b.width * 2.4), int(b.height * 2.4))).crop((300, 0, 300 + W, H)) if False else b, (0, 0))
    c = c.resize((W // 8, H // 8)).filter(ImageFilter.GaussianBlur(3)).resize((W, H))
    return Image.blend(c, Image.new("RGB", (W, H), (14, 15, 20)), 0.72)
BGCACHE = {}
def bgc(k):
    if k not in BGCACHE:
        src = IM[k]; sc = max(W / src.width, H / src.height) * 1.1
        b = src.resize((int(src.width * sc), int(src.height * sc))); x = (b.width - W) // 2; y = (b.height - H) // 2
        b = b.crop((x, y, x + W, y + H)).filter(ImageFilter.GaussianBlur(28))
        BGCACHE[k] = Image.blend(b, Image.new("RGB", (W, H), (12, 13, 18)), 0.7)
    return BGCACHE[k].copy()

def shadow_card(img, card, x, y, r=30):
    cw, ch = card.size
    sh = Image.new("RGBA", (cw + 120, ch + 120), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((60, 70, cw + 60, ch + 70), r, fill=(0, 0, 0, 170))
    sh = sh.filter(ImageFilter.GaussianBlur(28)); img.paste(sh, (int(x - 60), int(y - 60)), sh)
    m = Image.new("L", card.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, cw, ch), r, fill=255)
    img.paste(card, (int(x), int(y)), m)

def shot(img, key, t, t0, t1, r0=None, r1=None, y=330, w=1000, hl=None, maxh=1150, enter=True):
    """Desktop/mobile capture as a card; camera moves from region r0 to r1 between t0..t1; hl=(x0,y0,x1,y1,tstart) in capture px."""
    src = IM[key]; r0 = r0 or (0, 0, src.width, src.height); r1 = r1 or r0
    k = eio((t - t0) / max(0.01, t1 - t0))
    rg = [a + (b - a) * k for a, b in zip(r0, r1)]
    rw, rh = rg[2] - rg[0], rg[3] - rg[1]
    h = int(w * rh / rw)
    if h > maxh: h = maxh; ww = int(maxh * rw / rh)
    else: ww = w
    crop = src.crop(tuple(int(v) for v in rg)).resize((ww, h), Image.LANCZOS)
    if hl and t > hl[4]:
        a = eo((t - hl[4]) / 0.3); dd = ImageDraw.Draw(crop); sx = ww / rw; sy = h / rh
        x0, y0, x1, y1 = (hl[0] - rg[0]) * sx, (hl[1] - rg[1]) * sy, (hl[2] - rg[0]) * sx, (hl[3] - rg[1]) * sy
        pad = 16 * (1 - a) + 8
        dd.rounded_rectangle((x0 - pad, y0 - pad, x1 + pad, y1 + pad), 16, outline=Y, width=8)
    p = eo((t - t0 + 0.05) / 0.35) if enter else 1
    shadow_card(img, crop, (W - ww) / 2, y + (1 - p) * 200)

def big(img, lines, t, t0, y, size=118, gap=None, stroke=True):
    d = ImageDraw.Draw(img); gap = gap or size * 1.12
    for i, segs in enumerate(lines):
        p = (t - t0 - i * 0.15) / 0.25
        if p <= 0: continue
        s = size * (0.7 + 0.3 * eb(p)); f = font(FX, s)
        tw = sum(d.textlength(w, font=f) for w, _ in segs)
        if tw > W - 90: s *= (W - 90) / tw; f = font(FX, s); tw = sum(d.textlength(w, font=f) for w, _ in segs)
        x = W / 2 - tw / 2
        for w, c in segs:
            d.text((x, y + i * gap), w, font=f, fill=c, anchor="lm", stroke_width=int(s * 0.09) if stroke else 0, stroke_fill=BK)
            x += d.textlength(w, font=f)

def chip(img, text, t, t0, x, y, fill, color=WH, size=50):
    if t < t0 + 0.03: return
    p = eb((t - t0) / 0.3)
    if p <= 0.05: return
    d = ImageDraw.Draw(img); f = font(FB, size * p); tw = d.textlength(text, font=f)
    d.rounded_rectangle((x - tw / 2 - 32, y - size * 0.95 * p, x + tw / 2 + 32, y + size * 0.95 * p), 28, fill=fill)
    d.text((x, y), text, font=f, fill=color, anchor="mm")

def label(img, text, t, t0, y=150, fill=Y, color=BK, size=32):
    p = eo((t - t0) / 0.3)
    if p <= 0: return
    d = ImageDraw.Draw(img); f = font(FB, size); tw = d.textlength(text, font=f); yy = y - (1 - p) * 30
    d.rounded_rectangle((W / 2 - tw / 2 - 26, yy - 30, W / 2 + tw / 2 + 26, yy + 30), 30, fill=fill)
    d.text((W / 2, yy), text, font=f, fill=color, anchor="mm")

def timer(img, t, start, stop, real=100, y=230):
    """Build timer: counts 0 -> real seconds between start..stop (sped up), labelled honestly."""
    if t < start: return
    k = clamp((t - start) / (stop - start)); secs = int(real * k)
    d = ImageDraw.Draw(img); txt = f"{secs // 60:02d}:{secs % 60:02d}"
    done = k >= 1
    d.rounded_rectangle((W / 2 - 200, y - 62, W / 2 + 200, y + 62), 30, fill=G if done else (22, 23, 30), outline=G, width=5)
    d.text((W / 2 - 120, y), "●" if not done else "✓", font=font(FB, 40), fill=R if not done else BK, anchor="mm")
    d.ellipse((W / 2 - 140, y - 18, W / 2 - 104, y + 18), fill=(R if int(t * 2) % 2 == 0 else (90, 30, 30)) if not done else BK)
    if done: d.line((W / 2 - 132, y, W / 2 - 124, y + 10, W / 2 - 110, y - 12), fill=G, width=6)
    d.text((W / 2 + 30, y), txt, font=font(FX, 78), fill=BK if done else WH, anchor="mm")
    d.text((W / 2, y + 92), "real build time" if done else "build timer", font=font(FB, 28), fill=(200, 200, 208), anchor="mm")

NICHES = ["Septic", "Tree removal", "Garage doors", "Pest control", "Water heaters", "Stump grinding", "Roof repair", "Gutters"]
COLS = [(255, 214, 64), (70, 210, 120), (80, 150, 255), (240, 72, 72)]
WHEEL = None
def wheel_img():
    global WHEEL
    if WHEEL: return WHEEL
    R0 = 420; wi = Image.new("RGBA", (2 * R0 + 20, 2 * R0 + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(wi); c0 = R0 + 10; n = len(NICHES)
    for i in range(n): d.pieslice((10, 10, 2 * R0 + 10, 2 * R0 + 10), i * 360 / n, (i + 1) * 360 / n, fill=COLS[i % 4], outline=BK, width=7)
    for i, nm in enumerate(NICHES):
        am = math.radians(i * 360 / n + 180 / n)
        tx = Image.new("RGBA", (380, 70), (0, 0, 0, 0)); ImageDraw.Draw(tx).text((370, 35), nm, font=font(FB, 42), fill=BK, anchor="rm")
        tx = tx.rotate(-math.degrees(am), expand=True, resample=Image.BICUBIC)
        wi.paste(tx, (int(c0 + math.cos(am) * 215 - tx.width / 2), int(c0 + math.sin(am) * 215 - tx.height / 2)), tx)
    d.ellipse((c0 - 64, c0 - 64, c0 + 64, c0 + 64), fill=BK)
    WHEEL = wi; return wi
def wheel(img, t, land, cx=W / 2, cy=1080, scale=1.0):
    i = NICHES.index("Pest control"); c = i * 45 + 22.5
    final = 270 - c + 360 * 5
    ang = final * eo(clamp(t / land)) if t < land else final
    wi = wheel_img().rotate(-ang, resample=Image.BICUBIC)
    if scale != 1: wi = wi.resize((int(wi.width * scale), int(wi.height * scale)))
    img.paste(wi, (int(cx - wi.width / 2), int(cy - wi.height / 2)), wi)
    d = ImageDraw.Draw(img); top = cy - 420 * scale
    d.polygon([(cx - 46, top - 50), (cx + 46, top - 50), (cx, top + 40)], fill=WH, outline=BK, width=4)
    if t >= land:
        k = clamp((t - land) / 0.6)
        if k < 1:
            r = 440 * scale + 120 * k; d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(255, 255, 255), width=int(10 * (1 - k)) + 1)

CITIES = ["Twin Falls, ID", "Joplin, MO", "Casper, WY", "Kokomo, IN", "Ames, IA", "Dothan, AL", "Prescott, AZ", "Bend, OR"]
def city_slot(img, t, t0, land, y):
    if t < t0: return
    d = ImageDraw.Draw(img)
    if t < land:
        idx = int((t - t0) * 12) % (len(CITIES) - 1); txt = CITIES[idx]; col = (200, 200, 208)
    else: txt = "BEND, OREGON"; col = Y
    p = eb((t - land) / 0.3) if t >= land else 1
    s = 96 * (0.8 + 0.2 * p) if t >= land else 80
    d.text((W / 2, y), txt.upper(), font=font(FX, s), fill=col, anchor="mm", stroke_width=8, stroke_fill=BK)

# ---------- captions from word timings ----------
CH = []; cur = []
for j, wd in enumerate(WORDS):
    cur.append(wd)
    gap = WORDS[j + 1][1] - wd[2] if j + 1 < len(WORDS) else 9
    if len(cur) == 3 or wd[0].endswith((".", ",", "?", ":", "...")) or gap > 0.12 or (j + 1 < len(WORDS) and WORDS[j + 1][0][0].isupper() and WORDS[j + 1][0] not in ("I", "I'm", "I'll")): CH.append(cur); cur = []
if cur: CH.append(cur)
NO_CAP = []
def captions(img, t, y=1590):
    if any(a <= t < b for a, b in NO_CAP): return
    ch = None
    for c in CH:
        if c[0][1] - 0.06 <= t < c[-1][2] + 0.22: ch = c
    if not ch: return
    d = ImageDraw.Draw(img); s0 = 84
    p = eb((t - ch[0][1] + 0.06) / 0.16); s = s0 * (0.86 + 0.14 * p); f = font(FX, s)
    txt = [w[0].upper().rstrip(",.:") .replace("...", "") for w in ch]
    sp = d.textlength(" ", font=f); tw = sum(d.textlength(w, font=f) for w in txt) + sp * (len(txt) - 1)
    if tw > W - 100:
        s *= (W - 100) / tw; f = font(FX, s); sp = d.textlength(" ", font=f); tw = sum(d.textlength(w, font=f) for w in txt) + sp * (len(txt) - 1)
    x = W / 2 - tw / 2
    for (w, a, b), tx in zip(ch, txt):
        d.text((x, y), tx, font=f, fill=Y if a - 0.03 <= t < b + 0.08 else WH, anchor="lm", stroke_width=10, stroke_fill=BK)
        x += d.textlength(tx, font=f) + sp

# ---------- timeline ----------
BUILD0, BUILD1 = T["hit"] + 0.1, T["done"]          # timer runs while the build screens play
def frame(t):
    if t < T["never"] - 0.15:                                       # hook: wheel lands on pest control, city slot -> Bend
        img = Image.new("RGB", (W, H), (16, 17, 23))
        big(img, [[("A WHEEL PICKED", WH)], [("MY NEXT BUSINESS", Y)]], t, -0.3, 260, size=96)
        wheel(img, t, T["pest"] - 0.05, cy=930, scale=0.85)
        if t >= T["pest"] - 0.05: chip(img, "PEST CONTROL", t, T["pest"] - 0.05, W / 2, 930, R, WH, 62)
        city_slot(img, t, T["pest"] + 0.3, T["bend"] - 0.05, 1405)
    elif t < T["so"] - 0.15:                                        # never built one
        img = Image.new("RGB", (W, H), (16, 17, 23))
        wheel(img, 99, 1, cy=980, scale=0.7)
        chip(img, "PEST CONTROL · BEND, OR", t, T["never"] - 0.15, W / 2, 980, R, WH, 46)
        chip(img, "never built one before", t, T["never"] + 0.6, W / 2, 460, (40, 41, 50), WH, 50)
    elif t < T["q"] - 0.15:                                         # Google check (real SERP)
        img = bgc("serp")
        if t < T["local"] - 0.1:
            shot(img, "serp", t, T["so"] - 0.15, T["packed"], r0=(150, 220, 1300, 745), r1=(185, 280, 760, 745), y=330)
            if t > T["packed"]: big(img, [[("IT'S ", WH), ("PACKED.", R)]], t, T["packed"] + 0.25, 1270, size=110)
        elif t < T["orkin"] - 0.1:
            shot(img, "serp", t, T["local"] - 0.1, T["local"] + 1.0, r0=(185, 280, 760, 745), r1=(185, 325, 560, 520), y=380,
                 hl=(235, 355, 330, 377, T["local"] + 1.1), enter=False)
            chip(img, "2.2K reviews", t, T["local"] + 1.3, W / 2, 1290, Y, BK, 56)
        else:
            img = bgc("serp")
            for j, (dom, k) in enumerate([("orkin.com", 0.0), ("terminixcentraloregon.com", 0.75), ("yelp.com", 1.5), ("homeadvisor.com", 2.0)]):
                chip(img, dom, t, T["orkin"] - 0.1 + k, W / 2, 520 + j * 170, WH, (30, 30, 40), 50)
            label(img, "REAL PAGE 1 · \"PEST CONTROL BEND OR\"", t, T["orkin"] - 0.1, y=300, fill=(40, 41, 50), color=WH)
    elif t < T["timer"] - 0.15:                                     # terrible pick? maybe. building anyway
        img = bgc("serp")
        big(img, [[("TERRIBLE", WH)], [("PICK?", R)]], t, T["q"] + 0.3, 640, size=150)
        if t > T["but"] - 0.15: chip(img, "building it anyway", t, T["but"] - 0.15, W / 2, 1060, G, BK, 58)
    elif t < T["finds"] - 0.15:                                     # timer + niche/city typed in SetToRank
        img = bgc("s2_filled")
        shot(img, "s2_filled", t, T["timer"] - 0.15, T["pest2"] + 0.4, r0=(0, 0, 1470, 801), r1=(380, 270, 1090, 680), y=470)
        label(img, "SETTORANK · REAL BUILD", t, T["timer"] - 0.15, y=150, fill=PU, color=WH)
        timer(img, t, 10**6, 10**6 + 1)
        if T["timer"] - 0.15 <= t:
            d = ImageDraw.Draw(img); d.rounded_rectangle((W / 2 - 200, 230 - 62, W / 2 + 200, 230 + 62), 30, fill=(22, 23, 30), outline=G, width=5)
            d.text((W / 2 + 30, 230), "00:00", font=font(FX, 78), fill=WH, anchor="mm"); d.ellipse((W / 2 - 140, 212, W / 2 - 104, 248), fill=R)
    elif t < T["then"] - 0.15:                                      # services suggested
        img = bgc("s3_services")
        shot(img, "s3_services", t, T["finds"] - 0.15, T["finds"] + 1.2, r0=(380, 260, 1090, 720), r1=(395, 400, 1075, 650), y=520,
             hl=(410, 505, 1005, 600, T["finds"] + 1.6), enter=True)
        label(img, "SERVICES IT SUGGESTED", t, T["finds"] - 0.15, y=360, fill=Y)
    elif t < T["eight"] - 0.15:                                     # nearby towns
        img = bgc("s4_cities")
        shot(img, "s4_cities", t, T["then"] - 0.15, T["then"] + 1.0, r0=(380, 260, 1090, 700), r1=(395, 375, 1075, 600), y=520,
             hl=(410, 460, 985, 550, T["then"] + 1.2))
        label(img, "REAL TOWNS NEARBY", t, T["then"] - 0.15, y=360, fill=Y)
    elif t < T["one"] - 0.15:                                       # 18 pages, hit build
        img = bgc("s6_buildbtn")
        if t < T["hit"] - 0.1:
            shot(img, "s6_review", t, T["eight"] - 0.15, T["eight"] + 0.8, r0=(380, 260, 1090, 740), r1=(395, 370, 1075, 740), y=470,
                 hl=(400, 700, 1070, 735, T["eight"] + 0.3))
            big(img, [[("18 PAGES", Y)]], t, T["eight"], 330, size=110)
        else:
            shot(img, "s6_buildbtn", t, T["hit"] - 0.1, T["hit"] + 0.6, r0=(380, 260, 1090, 600), r1=(380, 440, 1090, 580), y=600,
                 hl=(395, 478, 1075, 528, T["hit"] + 0.15), enter=False)
            timer(img, t, BUILD0, BUILD1)
    elif t < T["done"] - 0.1:                                       # building (real progress screens), timer runs
        img = bgc("b0_research")
        k = (t - (T["one"] - 0.15)) / max(0.1, T["done"] - T["one"])
        key = "b0_research" if k < 0.4 else ("b1_photos" if k < 0.75 else "b2_checking")
        shot(img, key, t, T["one"] - 0.15, T["done"], r0=(230, 250, 840, 440), r1=(260, 260, 810, 430), y=560, enter=(key == "b0_research"))
        timer(img, t, BUILD0, BUILD1)
    elif t < T["oregon"] - 0.15:                                    # done: real site
        img = bgc("m_hero")
        shot(img, "m_hero", t, T["done"] - 0.1, T["oregon"], r0=(0, 0, 780, 801), r1=(0, 20, 780, 780), y=440, w=880)
        timer(img, t, BUILD0, BUILD1, y=230)
    elif t < T["check"] - 0.15:                                     # local info on the site
        img = bgc("m_costs")
        if t < T["who"] - 0.1:
            shot(img, "m_costs", t, T["oregon"] - 0.15, T["who"], r0=(0, 0, 780, 801), r1=(0, 180, 780, 700), y=380, w=900,
                 hl=(40, 235, 740, 645, T["oregon"] + 0.4))
            label(img, "OREGON PRICE RANGES · ON THE SITE", t, T["oregon"] - 0.15, y=230, fill=G)
        else:
            shot(img, "m_license", t, T["who"] - 0.1, T["check"], r0=(0, 180, 780, 700), r1=(0, 300, 780, 620), y=420, w=900,
                 hl=(36, 330, 720, 590, T["who"] + 0.4))
            label(img, "WHO LICENSES PEST CONTROL IN OREGON", t, T["who"] - 0.1, y=230, fill=G)
    elif t < T["honest"] - 0.15:                                    # quality check cut 9 claims
        img = bgc("b3_quality")
        shot(img, "b3_quality", t, T["check"] - 0.15, T["check"] + 1.4, r0=(55, 100, 900, 330), r1=(55, 100, 600, 240), y=470,
             hl=(66, 110, 565, 142, T["check"] + 1.1))
        chip(img, "9 claims it couldn't back up: cut", t, T["check"] + 1.6, W / 2, 1230, Y, BK, 46)
        label(img, "AUTOMATIC QUALITY CHECK", t, T["check"] - 0.15, y=330, fill=(40, 41, 50), color=WH)
    elif t < T["next"] - 0.15:                                      # honest part
        img = bgc("serp")
        big(img, [[("HERE'S THE", WH)], [("HONEST PART", Y)]], t, T["honest"], 420, size=100)
        if t > T["built"] - 0.15: big(img, [[("BUILT ", WH), ("≠", R), (" RANKED", WH)]], t, T["built"] - 0.1, 760, size=120)
        if t > T["built"] + 0.9: chip(img, "hidden from Google until it gets its own domain", t, T["built"] + 0.9, W / 2, 960, (40, 41, 50), WH, 36)
        if t > T["crowded"] - 0.1: chip(img, "+ Bend is crowded", t, T["crowded"] - 0.1, W / 2, 1110, R, WH, 54)
    else:                                                           # next episode
        img = bgc("m_near")
        shot(img, "m_near", t, T["next"] - 0.15, DUR, r0=(0, 180, 780, 801), r1=(0, 200, 780, 700), y=620, w=820, enter=True)
        big(img, [[("NEXT:", (200, 200, 208))], [("IS MADRAS", WH)], [("THE EASIER DOOR?", Y)]], t, T["next"], 240, size=92)
        label(img, "NICHE ROULETTE · EP. 3", t, T["next"] + 1.2, y=1420, fill=G)
    captions(img, t)
    d = ImageDraw.Draw(img); d.rectangle((0, H - 14, W * t / DUR, H), fill=Y)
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
        if i % 300 == 0: print(i, n, file=sys.stderr)
    p.stdin.close(); p.wait(); print("DUR", DUR)
