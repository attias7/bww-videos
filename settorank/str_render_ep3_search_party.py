#!/usr/bin/env python3
"""SetToRank 'Search Party' Ep.1 — emergency plumber in 5 small towns (real results, Dec 15 2026)."""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
FD = "/usr/share/fonts/truetype/google-fonts"
FB, FM, FR = f"{FD}/Poppins-Bold.ttf", f"{FD}/Poppins-Medium.ttf", f"{FD}/Poppins-Regular.ttf"
FX = f"{FD}/Poppins-ExtraBold.ttf" if os.path.exists(f"{FD}/Poppins-ExtraBold.ttf") else FB
_fc = {}
def font(p, s):
    k = (p, max(6, int(s)))
    if k not in _fc: _fc[k] = ImageFont.truetype(p, k[1])
    return _fc[k]
BG = (246, 247, 250); INK = (24, 26, 33); GREY = (120, 125, 135); LG = (226, 228, 234)
RED = (229, 57, 53); GRN = (30, 170, 90); BLU = (66, 133, 244); YEL = (255, 205, 40); WH = (255, 255, 255)
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def eb(x):
    x = clamp(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

E = "/home/claude/v2/ep3/"
WORDS = json.load(open(E + "words.json"))
RES = json.load(open(E + "results.json"))
DUR = round(WORDS[-1][2] + 1.0, 2)
def find(word, after=0):
    for i in range(after, len(WORDS)):
        if WORDS[i][0].lower().strip(".,?:!'\"").startswith(word.lower()): return i
    raise KeyError(word)
def wt(i): return WORDS[i][1]
i_ham = find("Hamilton"); i_ala = find("Alamosa"); i_elko = find("Elko"); i_then = find("Then", i_elko); i_win = find("Winnemucca", i_then)
i_y1 = find("Yelp", i_win); seq = [i_y1]
for w in ["Facebook", "Yelp", "Angi", "directory", "Yellow", "Yelp"]: seq.append(find(w, seq[-1] + 1))
i_first = find("first", seq[-1]); i_eight = find("eight", i_first); i_five = find("Number", i_eight); i_madras = find("Madras", i_five)
i_packed = find("Packed", i_madras); i_so = find("So", i_packed); i_gap = find("That's", i_so); i_some = find("Someone", i_gap)
i_rr = find("That's", i_some); i_it = find("It", i_rr); i_comment = find("Comment", i_it)
T = dict(ham=wt(i_ham), ala=wt(i_ala), elko=wt(i_elko), then=wt(i_then), win=wt(i_win), first=wt(i_first), eight=wt(i_eight),
         five=wt(i_five), so=wt(i_so), gap=wt(i_gap), some=wt(i_some), rr=wt(i_rr), it=wt(i_it), comment=wt(i_comment))
WIN_SEQ = [wt(i) for i in seq]
print({k: round(v, 2) for k, v in T.items()}, [round(x, 2) for x in WIN_SEQ], file=sys.stderr)

SHOT = Image.open(E + "serp_winn_real.jpg").convert("RGB")
d0 = ImageDraw.Draw(SHOT)
for y in (185, 365, 545, 725): d0.rectangle((180, y, 760, y + 26), fill=WH)        # SEO-extension stat rows
d0.rectangle((740, 18, 900, 54), fill=WH)                                          # extension counters in search bar
SHOT = SHOT.crop((150, 0, 1000, 801))

def gsearch(img, t, t0, text, y, w=940, typing=True, focus=True):
    d = ImageDraw.Draw(img); x0 = (W - w) / 2
    d.rounded_rectangle((x0 + 4, y + 8, x0 + w + 4, y + 118), 56, fill=(215, 218, 226))
    d.rounded_rectangle((x0, y, x0 + w, y + 110), 56, fill=WH, outline=(218, 220, 226), width=3)
    cx, cy = x0 + 60, y + 55
    d.ellipse((cx - 18, cy - 18, cx + 12, cy + 12), outline=GREY, width=5); d.line((cx + 8, cy + 8, cx + 22, cy + 22), fill=GREY, width=6)
    n = len(text) if not typing else int(clamp((t - t0) / max(0.4, len(text) * 0.045)) * len(text))
    cur = "|" if typing and n < len(text) and int(t * 3) % 2 == 0 else ""
    f = font(FM, 44)
    s = text[:n]
    while d.textlength(s + cur, font=f) > w - 150: s = s[1:]
    d.text((x0 + 100, cy), s + cur, font=f, fill=INK, anchor="lm")

def glogo(img, x, y, size=70):
    d = ImageDraw.Draw(img); f = font(FB, size)
    for ch, c in zip("Google", [BLU, RED, (251, 188, 5), BLU, (52, 168, 83), RED]):
        d.text((x, y), ch, font=f, fill=c, anchor="lm"); x += d.textlength(ch, font=f)

def head(img, lines, t, t0, y, size=96, gap=None, cols=None):
    d = ImageDraw.Draw(img); gap = gap or size * 1.1
    for i, segs in enumerate(lines):
        p = (t - t0 - i * 0.12) / 0.25
        if p <= 0: continue
        s = size * (0.75 + 0.25 * eb(p)); f = font(FX, s)
        tw = sum(d.textlength(w, font=f) for w, _ in segs)
        if tw > W - 80: s *= (W - 80) / tw; f = font(FX, s); tw = sum(d.textlength(w, font=f) for w, _ in segs)
        x = W / 2 - tw / 2
        for w, c in segs: d.text((x, y + i * gap), w, font=f, fill=c, anchor="lm"); x += d.textlength(w, font=f)

TOWNS = ["Hamilton, MT", "Alamosa, CO", "Elko, NV", "Winnemucca, NV", "Madras, OR"]
def tracker(img, t, active, y=1460):
    d = ImageDraw.Draw(img)
    for i, tn in enumerate(TOWNS):
        x = 120 + i * 210; on = i == active; done = i < active
        r = 40 if on else 32
        col = (RED if i == 3 else INK) if on else ((180, 184, 192) if not done else GREY)
        d.ellipse((x - r, y - r, x + r, y + r), fill=col if on or done else WH, outline=col, width=4)
        d.text((x, y), str(i + 1), font=font(FB, 38 if on else 30), fill=WH if (on or done) else col, anchor="mm")
        d.text((x, y + 66), tn.split(",")[0], font=font(FB if on else FM, 24), fill=INK if on else GREY, anchor="mm")

KIND = {"local": (GRN, "plumber's own site"), "dir": ((150, 154, 162), "directory / social"), "chain": (BLU, "national chain")}
def results(img, t, town, t0, step=0.22, y0=420, times=None, xmark=False, upto=8):
    d = ImageDraw.Draw(img)
    for i, (dom, title, kind) in enumerate(RES[town][:upto]):
        ts = (times[i] if times and i < len(times) else t0 + i * step)
        p = eo((t - ts) / 0.25)
        if p <= 0: continue
        y = y0 + i * 118 + (1 - p) * 40
        col, _ = KIND[kind]
        card = (WH)
        d.rounded_rectangle((60, y, W - 60, y + 104), 18, fill=card, outline=(230, 232, 238), width=2)
        d.rounded_rectangle((60, y, 78, y + 104), 9, fill=col)
        d.text((104, y + 30), f"{i + 1}.  {dom}", font=font(FM, 28), fill=(60, 120, 70) if kind == "local" else GREY, anchor="lm")
        lim = 36 if (xmark and kind != "local") or kind == "local" else 44
        tt = title if len(title) <= lim else title[:lim - 2] + "…"
        d.text((104, y + 70), tt, font=font(FB, 34), fill=(26, 13, 171), anchor="lm")
        if kind == "local":
            d.rounded_rectangle((W - 330, y + 14, W - 80, y + 50), 18, fill=(225, 245, 233)); d.text((W - 205, y + 32), "PLUMBER'S SITE", font=font(FB, 22), fill=GRN, anchor="mm")
        elif xmark:
            k = eo((t - ts - 0.15) / 0.2)
            if k > 0:
                cx, cy = W - 120, y + 52; r = 26 * k
                d.line((cx - r, cy - r, cx + r, cy + r), fill=RED, width=8); d.line((cx - r, cy + r, cx + r, cy - r), fill=RED, width=8)

def legend(img, y=360):
    d = ImageDraw.Draw(img); x = 80
    for k in ["local", "dir", "chain"]:
        col, lab = KIND[k]; d.rounded_rectangle((x, y - 12, x + 24, y + 12), 6, fill=col); d.text((x + 36, y), lab, font=font(FM, 26), fill=GREY, anchor="lm")
        x += 36 + d.textlength(lab, font=font(FM, 26)) + 50

def town_title(img, t, t0, n, name, color=INK):
    d = ImageDraw.Draw(img); p = eb((t - t0) / 0.25)
    if p <= 0: return
    d.text((W / 2, 250), f"#{n}  {name.upper()}", font=font(FX, 82 * (0.8 + 0.2 * p)), fill=color, anchor="mm")

def shadow_card(img, card, x, y, r=26):
    cw, ch = card.size
    sh = Image.new("RGBA", (cw + 120, ch + 120), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((60, 70, cw + 60, ch + 70), r, fill=(0, 0, 0, 90))
    sh = sh.filter(ImageFilter.GaussianBlur(26)); img.paste(sh, (int(x - 60), int(y - 60)), sh)
    m = Image.new("L", card.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, cw, ch), r, fill=255)
    img.paste(card, (int(x), int(y)), m)

def flow(img, t, t0):
    d = ImageDraw.Draw(img)
    steps = [("burst pipe search", INK), ("one plain local site", BLU), ("call goes to a real plumber", GRN), ("plumber pays rent for the site", (200, 140, 0))]
    for i, (lab, c) in enumerate(steps):
        p = eo((t - t0 - i * 0.45) / 0.3)
        if p <= 0: continue
        y = 520 + i * 210 + (1 - p) * 30
        d.rounded_rectangle((150, y, W - 150, y + 130), 30, fill=WH, outline=c, width=6)
        d.text((W / 2, y + 65), lab, font=font(FB, 44), fill=c, anchor="mm")
        if i < 3: d.polygon([(W / 2 - 22, y + 148), (W / 2 + 22, y + 148), (W / 2, y + 190)], fill=(190, 194, 202))

# captions: chunk on sentence starts / punctuation, max 3 words
CH = []; cur = []
for j, wd in enumerate(WORDS):
    cur.append(wd)
    nxt = WORDS[j + 1][0] if j + 1 < len(WORDS) else ""
    if len(cur) == 3 or wd[0].endswith((".", ",", "?", ":")) or (nxt[:1].isupper() and nxt not in ("I", "I'll", "I'm")): CH.append(cur); cur = []
if cur: CH.append(cur)
def captions(img, t, y=1690):
    ch = None
    for c in CH:
        if c[0][1] - 0.06 <= t < c[-1][2] + 0.2: ch = c
    if not ch: return
    d = ImageDraw.Draw(img); p = eb((t - ch[0][1] + 0.06) / 0.16); s = 76 * (0.86 + 0.14 * p); f = font(FX, s)
    txt = [w[0].upper().rstrip(",.:?").replace("...", "") + ("?" if w[0].endswith("?") else "") for w in ch]
    sp = d.textlength(" ", font=f); tw = sum(d.textlength(w, font=f) for w in txt) + sp * (len(txt) - 1)
    if tw > W - 100: s *= (W - 100) / tw; f = font(FX, s); sp = d.textlength(" ", font=f); tw = sum(d.textlength(w, font=f) for w in txt) + sp * (len(txt) - 1)
    x = W / 2 - tw / 2
    for (w, a, b), tx in zip(ch, txt):
        on = a - 0.03 <= t < b + 0.08
        d.text((x, y), tx, font=f, fill=RED if on else INK, anchor="lm", stroke_width=8, stroke_fill=WH)
        x += d.textlength(tx, font=f) + sp

def frame(t):
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    if t < T["ham"] - 0.1:                                                  # hook
        head(img, [[("I GOOGLED THIS IN", INK)], [("5 SMALL TOWNS", INK)]], t, -0.3, 300, size=92)
        glogo(img, W / 2 - 165, 600, 100)
        gsearch(img, t, 0.0, "emergency plumber", 700)
        head(img, [[("LOOK AT ", INK), ("#4", RED)]], t, 1.2, 1010, size=130)
        tracker(img, t, -1)
    elif t < T["then"] - 0.1:                                               # towns 1-3 quick
        idx = 0 if t < T["ala"] - 0.1 else (1 if t < T["elko"] - 0.1 else 2)
        t0 = [T["ham"], T["ala"], T["elko"]][idx] - 0.1
        town_title(img, t, t0, idx + 1, TOWNS[idx])
        legend(img)
        results(img, t, TOWNS[idx], t0 + 0.15, step=0.12, upto=8)
        tracker(img, t, idx)
    elif t < T["five"] - 0.1:                                               # Winnemucca reveal
        town_title(img, t, T["then"] + 0.3, 4, TOWNS[3], RED)
        legend(img)
        times = [x - 0.05 for x in WIN_SEQ] + [T["eight"] - 0.25]
        if t < T["first"] - 0.1 or t >= T["eight"] - 0.3:
            results(img, t, TOWNS[3], 0, times=times, xmark=True, upto=8 if t >= T["eight"] - 0.3 else 7)
        else:
            results(img, t, TOWNS[3], 0, times=times, xmark=True, upto=7)
            head(img, [[("FIRST PLUMBER'S OWN WEBSITE?", RED)]], t, T["first"] - 0.1, 1335, size=58)
        if t >= T["eight"] - 0.3:
            p = eb((t - T["eight"] + 0.1) / 0.3)
            if p > 0: d.rounded_rectangle((W / 2 - 300, 1375, W / 2 + 300, 1375 + 110 * p), 30, fill=GRN); d.text((W / 2, 1375 + 55 * p), "NUMBER 8", font=font(FX, 78 * p), fill=WH, anchor="mm")
        if t < T["eight"] - 0.3: tracker(img, t, 3)
    elif t < T["so"] - 0.1:                                                 # Madras packed
        town_title(img, t, T["five"] - 0.1, 5, TOWNS[4])
        legend(img)
        results(img, t, TOWNS[4], T["five"], step=0.1, upto=8)
        if t > T["five"] + 1.4:
            p = eb((t - T["five"] - 1.4) / 0.3); f = font(FX, 120 * max(0.1, p))
            st = Image.new("RGBA", (700, 220), (0, 0, 0, 0)); ds = ImageDraw.Draw(st)
            ds.rounded_rectangle((10, 10, 690, 210), 26, outline=INK, width=14); ds.text((350, 110), "PACKED", font=font(FX, 120), fill=INK, anchor="mm")
            st = st.rotate(-8, expand=True, resample=Image.BICUBIC); s = 1.5 - 0.5 * clamp(p)
            st = st.resize((int(st.width * s), int(st.height * s))); img.paste(st, (int(W / 2 - st.width / 2), int(860 - st.height / 2)), st)
        tracker(img, t, 4)
    elif t < T["some"] - 0.1:                                               # the real screenshot + gap
        k = clamp((t - T["so"]) / 3.5); z = 1.25 + 0.1 * k
        sw, sh = SHOT.size; cw, ch_ = int(sw / z), int(sh / z)
        crop = SHOT.crop((20, 60, 20 + cw, 60 + ch_)).resize((960, int(960 * ch_ / cw)))
        shadow_card(img, crop, 60, 330)
        d = ImageDraw.Draw(img)
        d.rounded_rectangle((W / 2 - 330, 240, W / 2 + 330, 296), 28, fill=INK); d.text((W / 2, 268), "REAL RESULTS · WINNEMUCCA · DEC 15, 2026", font=font(FB, 24), fill=WH, anchor="mm")
        if t > T["gap"] - 0.1: head(img, [[("THAT'S A ", INK), ("GAP.", RED)]], t, T["gap"] - 0.1, 1360, size=120)
    elif t < T["it"] - 0.1:                                                 # how it works
        head(img, [[("ONE PLAIN SITE", INK)]], t, T["some"] - 0.1, 330, size=84)
        flow(img, t, T["some"] + 0.2)
        if t > T["rr"] - 0.1: head(img, [[("= RANK & RENT", BLU)]], t, T["rr"] - 0.1, 1420, size=90)
    elif t < T["comment"] - 0.1:                                            # honest caveat
        head(img, [[("THE HONEST PART", INK)]], t, T["it"] - 0.1, 400, size=90)
        for i, (lab, dt) in enumerate([("ranking takes months", 0.3), ("the map pack is a separate fight", 1.4)]):
            p = eb((t - T["it"] - dt) / 0.3)
            if p <= 0: continue
            y = 700 + i * 220
            d.rounded_rectangle((110, y, W - 110, y + 150 * p), 34, fill=WH, outline=RED, width=6)
            d.text((W / 2, y + 75 * p), lab, font=font(FB, 44 * p), fill=INK, anchor="mm")
    else:                                                                   # CTA
        head(img, [[("COMMENT A", INK)], [("SMALL TOWN", RED)]], t, T["comment"] - 0.1, 420, size=120)
        p = eb((t - T["comment"] - 0.6) / 0.35)
        if p > 0:
            x0, y0 = 150, 820
            d.rounded_rectangle((x0, y0, W - 150, y0 + 190 * p), 40, fill=WH, outline=(220, 222, 228), width=3)
            d.ellipse((x0 + 34, y0 + 40, x0 + 124, y0 + 130), fill=LG)
            if p > 0.6:
                d.text((x0 + 150, y0 + 70), "your comment", font=font(FB, 32), fill=GREY, anchor="lm")
                d.text((x0 + 150, y0 + 125), "[your small town]", font=font(FB, 44), fill=INK, anchor="lm")
        if t > T["comment"] + 1.4:
            q = eo((t - T["comment"] - 1.4) / 0.3)
            gsearch(img, t, T["comment"] + 1.5, "emergency plumber [your town]", 1150, typing=True)
        label_y = 1430
        if t > T["comment"] + 2.0:
            d.text((W / 2, label_y), "I'll run the exact same search", font=font(FM, 38), fill=GREY, anchor="mm")
    captions(img, t)
    d = ImageDraw.Draw(img); d.rectangle((0, H - 14, W * t / DUR, H), fill=RED)
    return img

if __name__ == "__main__":
    if os.environ.get("MODE") == "stills":
        ts = [float(x) for x in os.environ["TS"].split(",")]
        ims = [frame(t).resize((360, 640)) for t in ts]
        m = Image.new("RGB", (360 * len(ims), 640))
        for i, im in enumerate(ims): m.paste(im, (i * 360, 0))
        m.save(os.environ.get("OUT", "/tmp/stills.jpg"), quality=88); sys.exit()
    out = os.environ["OUT"]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print("DUR", DUR)
