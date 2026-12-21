import cairocffi as cairo, math, subprocess, os, numpy as np, wave

W, H, FPS = 1080, 1920, 30
LIME = (0.784, 0.941, 0.192)
WHITE = (1, 1, 1)
RED = (0.93, 0.27, 0.24)
BLUE = (0.20, 0.50, 1.0)
YEL = (1.0, 0.82, 0.25)
GREEN = (0.25, 0.85, 0.45)
BG = (0.05, 0.06, 0.05)
FONT = "Poppins"
from collections import namedtuple
_TE = namedtuple("TE","x_bearing y_bearing width height x_advance y_advance")
def TE(cr, s):
    return _TE(*cr.text_extents(s))

PX0, PY0, PW, PH = 40, 430, 1000, 780  # pitch rect on screen


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def interp(kf, t):
    if t <= kf[0][0]:
        return kf[0][1:]
    for (t0, *a), (t1, *b) in zip(kf, kf[1:]):
        if t0 <= t <= t1:
            u = ease((t - t0) / (t1 - t0)) if t1 > t0 else 1
            return tuple(x + (y - x) * u for x, y in zip(a, b))
    return kf[-1][1:]


def fade(t, t0, t1, f=0.2):
    if t < t0 or t > t1:
        return 0.0
    return min(1.0, (t - t0) / f, (t1 - t) / f)


class View:
    """Half-pitch view. Pitch metres: x 0..68 across, y 0 at the goal line (top if goal_top)."""

    def __init__(self, mx0=0, mx1=68, my0=0, goal_top=True):
        self.s = PW / (mx1 - mx0)
        self.mx0, self.my0 = mx0, my0
        self.my1 = my0 + PH / self.s
        self.goal_top = goal_top

    def p(self, x, y):
        sx = PX0 + (x - self.mx0) * self.s
        if self.goal_top:
            sy = PY0 + (y - self.my0) * self.s
        else:
            sy = PY0 + PH - (y - self.my0) * self.s
        return sx, sy


def set_font(cr, size, bold=True):
    cr.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    cr.set_font_size(size)


def rrect(cr, x, y, w, h, r):
    cr.new_sub_path()
    cr.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    cr.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    cr.close_path()


def draw_pitch(view):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    cr = cairo.Context(surf)
    cr.set_source_rgb(*BG)
    cr.paint()
    # grass with stripes
    cr.save()
    rrect(cr, PX0, PY0, PW, PH, 28)
    cr.clip()
    cr.set_source_rgb(0.09, 0.30, 0.15)
    cr.paint()
    stripe = 5.25
    y = 0.0
    i = 0
    while y < 110:
        if i % 2 == 0:
            a = view.p(-10, y)
            b = view.p(80, y + stripe)
            cr.rectangle(a[0], min(a[1], b[1]), b[0] - a[0], abs(b[1] - a[1]))
            cr.set_source_rgba(1, 1, 1, 0.035)
            cr.fill()
        y += stripe
        i += 1
    cr.set_source_rgba(1, 1, 1, 0.75)
    cr.set_line_width(max(2.5, view.s * 0.18))

    def line(pts, close=False):
        cr.move_to(*view.p(*pts[0]))
        for q in pts[1:]:
            cr.line_to(*view.p(*q))
        if close:
            cr.close_path()
        cr.stroke()

    line([(0, 0), (68, 0), (68, 52.5), (0, 52.5)], close=True)
    line([(13.85, 0), (13.85, 16.5), (54.15, 16.5), (54.15, 0)])
    line([(24.85, 0), (24.85, 5.5), (43.15, 5.5), (43.15, 0)])
    # goal (outside the line)
    line([(30.34, 0), (30.34, -1.8), (37.66, -1.8), (37.66, 0)])
    # penalty spot
    cx, cy = view.p(34, 11)
    cr.arc(cx, cy, max(4, view.s * 0.25), 0, 2 * math.pi)
    cr.fill()
    # D arc (outside the box)
    r = 9.15
    pts = []
    for k in range(0, 101):
        a = math.radians(-53 + 106 * k / 100)
        x = 34 + r * math.sin(a)
        yy = 11 + r * math.cos(a)
        if yy >= 16.5:
            pts.append((x, yy))
    if len(pts) > 1:
        line(pts)
    # centre circle half
    pts = [(34 + 9.15 * math.cos(math.radians(a)), 52.5 - 9.15 * math.sin(math.radians(a))) for a in range(0, 181, 3)]
    line(pts)
    cr.restore()
    return surf


class Entity:
    def __init__(self, color, kf, label=None, r=26, show=(-1, 999)):
        self.color, self.kf, self.label, self.r, self.show = color, kf, label, r, show


def draw_dot(cr, view, e, t, alpha=1.0):
    if not (e.show[0] <= t <= e.show[1]):
        return
    x, y = interp(e.kf, t)
    sx, sy = view.p(x, y)
    r = e.r
    cr.save()
    cr.set_source_rgba(0, 0, 0, 0.35 * alpha)
    cr.arc(sx + 3, sy + 5, r, 0, 2 * math.pi)
    cr.fill()
    cr.set_source_rgba(*e.color, alpha)
    cr.arc(sx, sy, r, 0, 2 * math.pi)
    cr.fill()
    cr.set_source_rgba(1, 1, 1, 0.9 * alpha)
    cr.set_line_width(4)
    cr.arc(sx, sy, r, 0, 2 * math.pi)
    cr.stroke()
    if e.label:
        set_font(cr, 24)
        ext = TE(cr, e.label)
        tw = ext.width
        cr.set_source_rgba(0, 0, 0, 0.6 * alpha)
        rrect(cr, sx - tw / 2 - 9, sy - r - 40, tw + 18, 32, 10)
        cr.fill()
        cr.set_source_rgba(1, 1, 1, alpha)
        cr.move_to(sx - tw / 2 - ext.x_bearing, sy - r - 15)
        cr.show_text(e.label)
    cr.restore()


def draw_ball(cr, view, kf, t, show=(-1, 999)):
    if not (show[0] <= t <= show[1]):
        return
    x, y = interp(kf, t)
    sx, sy = view.p(x, y)
    cr.set_source_rgba(0, 0, 0, 0.4)
    cr.arc(sx + 2, sy + 4, 13, 0, 2 * math.pi)
    cr.fill()
    cr.set_source_rgb(1, 1, 1)
    cr.arc(sx, sy, 13, 0, 2 * math.pi)
    cr.fill()
    cr.set_source_rgb(0.1, 0.1, 0.1)
    cr.arc(sx, sy, 5, 0, 2 * math.pi)
    cr.fill()


def wrap(cr, text, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if TE(cr, test).x_advance > maxw and cur:
            lines.append(cur)
            cur = w
        else:
            cur = test
    if cur:
        lines.append(cur)
    return lines


def text_block(cr, segments, cy, size, maxw=900, alpha=1.0, lh=1.18, box=False):
    """segments: list of lines; each line list of (text,color). centred block, cy = top y."""
    set_font(cr, size)
    y = cy
    for line in segments:
        full = "".join(s for s, _ in line)
        ext = TE(cr, full)
        x = W / 2 - ext.x_advance / 2
        if box:
            cr.set_source_rgba(0, 0, 0, 0.55 * alpha)
            rrect(cr, x - 22, y - size * 0.95, ext.x_advance + 44, size * 1.3, 16)
            cr.fill()
        for s, col in line:
            cr.move_to(x, y)
            cr.set_source_rgba(0, 0, 0, 0.45 * alpha)
            cr.move_to(x + 3, y + 4)
            cr.show_text(s)
            cr.move_to(x, y)
            cr.set_source_rgba(*col, alpha)
            cr.show_text(s)
            x += TE(cr, s).x_advance
        y += size * lh
    return y


def parse_marked(text, base=WHITE, hi=LIME):
    """'*word*' highlighted."""
    out = []
    parts = text.split("*")
    for i, p in enumerate(parts):
        if p:
            out.append((p, hi if i % 2 else base))
    return out


def title(cr, t, t0, t1, lines, size=74, cy=250):
    a = fade(t, t0, t1, 0.15)
    if a <= 0:
        return
    segs = [parse_marked(l) for l in lines]
    sc = 0.92 + 0.08 * ease((t - t0) / 0.2)
    cr.save()
    cr.translate(W / 2, cy)
    cr.scale(sc, sc)
    cr.translate(-W / 2, -cy)
    text_block(cr, segs, cy, size, alpha=a)
    cr.restore()


def tag(cr, text):
    set_font(cr, 30)
    ext = TE(cr, text)
    x = W / 2 - ext.x_advance / 2
    cr.set_source_rgb(*LIME)
    rrect(cr, x - 24, 92, ext.x_advance + 48, 54, 27)
    cr.fill()
    cr.set_source_rgb(0.05, 0.05, 0.05)
    cr.move_to(x, 130)
    cr.show_text(text)


def caption(cr, t, t0, t1, text, size=50, cy=1300):
    a = fade(t, t0, t1, 0.15)
    if a <= 0:
        return
    set_font(cr, size)
    words, on = [], False
    for w in text.split():
        st = on or w.startswith("*")
        if w.count("*") % 2:
            on = not on
        words.append((w.replace("*", ""), st))
    lines = wrap(cr, text.replace("*", ""), 760)
    segs, k = [], 0
    for ln in lines:
        seg = []
        for j, w in enumerate(ln.split()):
            seg.append(((" " if j else "") + w, LIME if words[k][1] else WHITE))
            k += 1
        segs.append(seg)
    dy = 14 * (1 - ease((t - t0) / 0.25))
    text_block(cr, segs, cy + dy, size, alpha=a, box=True, lh=1.32)


def note(cr, text):
    set_font(cr, 22, bold=False)
    ext = TE(cr, text)
    cr.set_source_rgba(1, 1, 1, 0.55)
    cr.move_to(PX0 + 24, PY0 + PH - 22)
    cr.show_text(text)


def arrow(cr, view, a, b, color, t, t0, t1, label=None, dashed=False, prog=None, width=9):
    al = fade(t, t0, t1, 0.15)
    if al <= 0:
        return
    (x0, y0), (x1, y1) = view.p(*a), view.p(*b)
    if prog is not None:
        x1 = x0 + (x1 - x0) * prog
        y1 = y0 + (y1 - y0) * prog
    cr.save()
    cr.set_source_rgba(*color, al)
    cr.set_line_width(width)
    cr.set_line_cap(cairo.LINE_CAP_ROUND)
    if dashed:
        cr.set_dash([22, 16])
    ang = math.atan2(y1 - y0, x1 - x0)
    cr.move_to(x0, y0)
    cr.line_to(x1 - 18 * math.cos(ang), y1 - 18 * math.sin(ang))
    cr.stroke()
    cr.set_dash([])
    cr.move_to(x1, y1)
    for d in (2.6, -2.6):
        pass
    cr.move_to(x1, y1)
    cr.line_to(x1 - 34 * math.cos(ang - 0.45), y1 - 34 * math.sin(ang - 0.45))
    cr.line_to(x1 - 34 * math.cos(ang + 0.45), y1 - 34 * math.sin(ang + 0.45))
    cr.close_path()
    cr.fill()
    if label:
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        badge(cr, mx, my, label, color, al)
    cr.restore()


def badge(cr, x, y, label, color, al=1.0, r=34):
    cr.set_source_rgba(0.05, 0.05, 0.05, 0.85 * al)
    cr.arc(x, y, r + 4, 0, 2 * math.pi)
    cr.fill()
    cr.set_source_rgba(*color, al)
    cr.arc(x, y, r, 0, 2 * math.pi)
    cr.fill()
    set_font(cr, r * 1.1)
    ext = TE(cr, label)
    cr.set_source_rgba(0.05, 0.05, 0.05, al)
    cr.move_to(x - ext.width / 2 - ext.x_bearing, y + ext.height / 2)
    cr.show_text(label)


def zone(cr, view, x, y, label, color, t, t0, t1, rm=3.2, show_badge=True, only_badge=False):
    al = fade(t, t0, t1, 0.15)
    if al <= 0:
        return
    sx, sy = view.p(x, y)
    if only_badge:
        badge(cr, sx, sy, label, color, al, r=30)
        return
    r = rm * view.s
    pulse = 1 + 0.06 * math.sin(t * 6)
    cr.set_source_rgba(*color, 0.22 * al)
    cr.arc(sx, sy, r * pulse, 0, 2 * math.pi)
    cr.fill()
    cr.set_source_rgba(*color, 0.95 * al)
    cr.set_line_width(5)
    cr.arc(sx, sy, r * pulse, 0, 2 * math.pi)
    cr.stroke()
    if show_badge:
        badge(cr, sx, sy, label, color, al, r=30)


def mark(cr, view, x, y, ok, t, t0, t1, size=46):
    al = fade(t, t0, t1, 0.12)
    if al <= 0:
        return
    sx, sy = view.p(x, y)
    sx += 46
    sy -= 46
    pop = 0.6 + 0.4 * ease((t - t0) / 0.18)
    r = size * pop
    cr.set_source_rgba(*(GREEN if ok else RED), al)
    cr.arc(sx, sy, r, 0, 2 * math.pi)
    cr.fill()
    cr.set_source_rgba(1, 1, 1, al)
    cr.set_line_width(9 * pop)
    cr.set_line_cap(cairo.LINE_CAP_ROUND)
    if ok:
        cr.move_to(sx - r * 0.45, sy)
        cr.line_to(sx - r * 0.1, sy + r * 0.35)
        cr.line_to(sx + r * 0.5, sy - r * 0.35)
    else:
        cr.move_to(sx - r * 0.38, sy - r * 0.38)
        cr.line_to(sx + r * 0.38, sy + r * 0.38)
        cr.move_to(sx + r * 0.38, sy - r * 0.38)
        cr.line_to(sx - r * 0.38, sy + r * 0.38)
    cr.stroke()


def timer(cr, t, t0, dur=3.0, cx=W / 2, cy=PY0 + PH / 2, k=1.0):
    if not (t0 <= t <= t0 + dur):
        return
    el = t - t0
    rem = math.ceil(dur - el - 1e-6)
    cr.save(); cr.translate(cx, cy); cr.scale(k, k); cr.translate(-cx, -cy)
    frac = (dur - el) / dur
    cr.set_source_rgba(0, 0, 0, 0.6)
    cr.arc(cx, cy, 130, 0, 2 * math.pi)
    cr.fill()
    cr.set_source_rgba(1, 1, 1, 0.18)
    cr.set_line_width(18)
    cr.arc(cx, cy, 112, 0, 2 * math.pi)
    cr.stroke()
    cr.set_source_rgb(*LIME)
    cr.set_line_cap(cairo.LINE_CAP_ROUND)
    cr.arc(cx, cy, 112, -math.pi / 2, -math.pi / 2 + 2 * math.pi * frac)
    cr.stroke()
    set_font(cr, 130)
    s = str(max(1, rem))
    ext = TE(cr, s)
    pop = 1 + 0.15 * max(0, 1 - ((el % 1.0) / 0.2))
    cr.save()
    cr.translate(cx, cy)
    cr.scale(pop, pop)
    cr.set_source_rgb(1, 1, 1)
    cr.move_to(-ext.width / 2 - ext.x_bearing, ext.height / 2)
    cr.show_text(s)
    cr.restore()
    cr.restore()


def dim(cr, t, t0, t1, amount=0.55):
    a = fade(t, t0, t1, 0.25) * amount
    if a > 0:
        cr.set_source_rgba(0, 0, 0, a)
        rrect(cr, PX0, PY0, PW, PH, 28)
        cr.fill()


def stamp(cr, t, t0, t1, text, color, cx=W / 2, cy=PY0 + 300, size=110, rot=-8):
    al = fade(t, t0, t1, 0.1)
    if al <= 0:
        return
    pop = 1.35 - 0.35 * ease((t - t0) / 0.15)
    set_font(cr, size)
    ext = TE(cr, text)
    cr.save()
    cr.translate(cx, cy)
    cr.rotate(math.radians(rot))
    cr.scale(pop, pop)
    cr.set_source_rgba(0, 0, 0, 0.5 * al)
    rrect(cr, -ext.x_advance / 2 - 30, -size * 0.85, ext.x_advance + 60, size * 1.15, 18)
    cr.fill()
    cr.set_source_rgba(*color, al)
    cr.set_line_width(8)
    rrect(cr, -ext.x_advance / 2 - 30, -size * 0.85, ext.x_advance + 60, size * 1.15, 18)
    cr.stroke()
    cr.move_to(-ext.x_advance / 2, size * 0.12)
    cr.show_text(text)
    cr.restore()


def end_card(cr, t, t0, t1, big, lines):
    a = fade(t, t0, t1, 0.25)
    if a <= 0:
        return
    cr.set_source_rgba(0.03, 0.035, 0.03, 0.9 * a)
    cr.rectangle(0, 0, W, H)
    cr.fill()
    y = text_block(cr, [parse_marked(l) for l in big], 760, 92, alpha=a)
    y += 40
    for l in lines:
        y = text_block(cr, [parse_marked(l)], y, 50, alpha=a) + 14
    set_font(cr, 40)
    s = "UNSCOUTED"
    ext = TE(cr, s)
    cr.set_source_rgba(*LIME, a)
    cr.move_to(W / 2 - ext.x_advance / 2, 1420)
    cr.show_text(s)


def vision_cone(cr, view, x, y, ang_deg, t, t0, t1, spread=34, length=16):
    al = fade(t, t0, t1, 0.15)
    if al <= 0:
        return
    sx, sy = view.p(x, y)
    L = length * view.s
    a0 = math.radians(ang_deg - spread)
    a1 = math.radians(ang_deg + spread)
    cr.move_to(sx, sy)
    cr.arc(sx, sy, L, a0, a1)
    cr.close_path()
    g = cairo.RadialGradient(sx, sy, 10, sx, sy, L)
    g.add_color_stop_rgba(0, 1, 0.85, 0.2, 0.45 * al)
    g.add_color_stop_rgba(1, 1, 0.85, 0.2, 0.0)
    cr.set_source(g)
    cr.fill()


def render(name, dur, draw_frame, outdir="out"):
    os.makedirs(outdir, exist_ok=True)
    tmp = f"{outdir}/{name}.tmp.mp4"
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    cr = cairo.Context(surf)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
                          "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    n = int(round(dur * FPS))
    for i in range(n):
        t = i / FPS
        draw_frame(cr, t)
        surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close()
    p.wait()
    assert p.returncode == 0
    os.replace(tmp, f"{outdir}/{name}_silent.mp4")


def still(name, t, draw_frame, outdir="stills"):
    os.makedirs(outdir, exist_ok=True)
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    cr = cairo.Context(surf)
    draw_frame(cr, t)
    surf.write_to_png(f"{outdir}/{name}_{t:05.2f}.png")


# ---------------- audio ----------------
SR = 44100


def _env(n, a=0.005, d=0.2):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)


def sfx(kind):
    if kind == "tick":
        n = int(0.06 * SR)
        t = np.arange(n) / SR
        return 0.55 * np.sin(2 * np.pi * 2200 * t) * _env(n, 0.001, 0.015)
    if kind == "ding":
        n = int(1.0 * SR)
        t = np.arange(n) / SR
        return 0.35 * (np.sin(2 * np.pi * 1318.5 * t) + 0.5 * np.sin(2 * np.pi * 1975.5 * t)) * _env(n, 0.002, 0.35)
    if kind == "buzz":
        n = int(0.32 * SR)
        t = np.arange(n) / SR
        return 0.22 * np.sign(np.sin(2 * np.pi * 110 * t)) * _env(n, 0.005, 0.2)
    if kind == "whoosh":
        n = int(0.4 * SR)
        rng = np.random.default_rng(1)
        x = rng.standard_normal(n)
        x = np.convolve(x, np.ones(20) / 20, mode="same")
        e = np.sin(np.pi * np.arange(n) / n) ** 2
        return 0.5 * x * e
    if kind == "kick":
        n = int(0.25 * SR)
        t = np.arange(n) / SR
        f = 60 + 90 * np.exp(-t / 0.03)
        return 0.9 * np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.001, 0.08)
    if kind == "net":
        n = int(0.9 * SR)
        rng = np.random.default_rng(2)
        x = rng.standard_normal(n)
        x = np.convolve(x, np.ones(6) / 6, mode="same")
        return 0.35 * x * _env(n, 0.01, 0.3)
    if kind == "thud":
        n = int(0.4 * SR)
        t = np.arange(n) / SR
        f = 45 + 60 * np.exp(-t / 0.05)
        return 1.0 * np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.001, 0.15)
    if kind == "pop":
        n = int(0.12 * SR)
        t = np.arange(n) / SR
        f = 500 + 900 * np.exp(-t / 0.02)
        return 0.35 * np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.001, 0.04)
    raise ValueError(kind)


def music(dur, bpm=104, seed=0):
    n = int(dur * SR)
    out = np.zeros(n)
    beat = 60 / bpm
    t = np.arange(n) / SR
    # chord pad: Am - F - C - G (one bar each)
    roots = [220.0, 174.61, 261.63, 196.0]
    thirds = [261.63, 220.0, 329.63, 246.94]
    fifths = [329.63, 261.63, 392.0, 293.66]
    bar = 4 * beat
    for i in range(int(dur / bar) + 1):
        s, e = int(i * bar * SR), min(n, int((i + 1) * bar * SR))
        if s >= n:
            break
        tt = t[s:e] - i * bar
        k = i % 4
        pad = sum(np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2 * f * tt) for f in (roots[k], thirds[k], fifths[k]))
        env = np.minimum(1, tt / 0.3) * np.minimum(1, (bar - tt) / 0.3)
        out[s:e] += 0.035 * pad * env
        # bass on 1 and 3
        for b in (0, 2):
            bs = s + int(b * beat * SR)
            m = min(int(beat * SR), n - bs)
            if m > 0:
                tb = np.arange(m) / SR
                out[bs:bs + m] += 0.22 * np.sin(2 * np.pi * roots[k] / 2 * tb) * np.exp(-tb / 0.35)
    # drums
    kick = sfx("kick") * 0.55
    rng = np.random.default_rng(seed)
    hat_n = int(0.04 * SR)
    hat = rng.standard_normal(hat_n) * _env(hat_n, 0.001, 0.012) * 0.12
    hat = hat - np.convolve(hat, np.ones(4) / 4, mode="same")
    nb = int(dur / beat) + 1
    for b in range(nb):
        s = int(b * beat * SR)
        if s >= n:
            break
        m = min(len(kick), n - s)
        out[s:s + m] += kick[:m]
        for h in (0.5,):
            hs = int((b + h) * beat * SR)
            if hs < n:
                m = min(hat_n, n - hs)
                out[hs:hs + m] += hat[:m]
        if b % 2 == 1:  # clap
            cn = int(0.12 * SR)
            if s + cn < n:
                c = rng.standard_normal(cn) * _env(cn, 0.002, 0.04) * 0.18
                out[s:s + cn] += c
    return out


def mix_audio(path, dur, events, duck=(), music_gain=0.55):
    n = int(dur * SR)
    m = music(dur + 1)[:n] * music_gain
    g = np.ones(n)
    for a, b in duck:
        s, e = int(a * SR), int(b * SR)
        ramp = int(0.08 * SR)
        g[s:e] = 0.12
        g[max(0, s - ramp):s] = np.linspace(1, 0.12, len(g[max(0, s - ramp):s]))
        g[e:e + ramp] = np.linspace(0.12, 1, len(g[e:e + ramp]))
    out = m * g
    # fade out end
    fo = int(0.6 * SR)
    out[-fo:] *= np.linspace(1, 0, fo)
    for t0, kind in events:
        x = sfx(kind)
        s = int(t0 * SR)
        m2 = min(len(x), n - s)
        if m2 > 0:
            out[s:s + m2] += x[:m2]
    out = np.tanh(out * 1.1) * 0.85
    pcm = (out * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def finish(name, dur, events, duck=(), outdir="out"):
    wav = f"{outdir}/{name}.wav"
    mix_audio(wav, dur, events, duck)
    tmp = f"{outdir}/{name}.tmp.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{outdir}/{name}_silent.mp4", "-i", wav, "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", tmp],
                   check=True)
    os.replace(tmp, f"{outdir}/{name}.mp4")
