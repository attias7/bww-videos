from engine import *

VIDEOS = {}


def base(cr, pitch):
    cr.set_source_surface(pitch, 0, 0)
    cr.paint()


# ===================== V1 Cutback =====================
def v1():
    view = View(14, 54, -3, True)
    pitch = draw_pitch(view)
    FZ, T0, RV = 2.4, 3.4, 6.4
    ents = {
        "W": Entity(BLUE, [(0, 52, 24), (2.4, 51.5, 2.2)], "WINGER"),
        "Y": Entity(YEL, [(0, 36, 25), (2.4, 35, 17.5), (RV, 35, 17.5), (RV + 1.2, 34, 11.6)], "YOU"),
        "CB1": Entity(RED, [(0, 30, 13), (2.4, 38.5, 4.2)]),
        "CB2": Entity(RED, [(0, 38, 16), (2.4, 35.5, 6.2)]),
        "M": Entity(RED, [(0, 43, 27.5), (2.4, 41, 23), (RV, 41, 23), (RV + 2, 39, 18)]),
        "GK": Entity(RED, [(0, 34, 1.4), (2.4, 36.4, 1.4)], "GK"),
    }
    ball = [(0, 51.5, 23.6), (2.4, 51.0, 2.7), (RV + 1.2, 51.0, 2.7), (RV + 1.9, 34.2, 11.0), (RV + 2.05, 34.2, 11.0),
            (RV + 2.45, 31.4, -0.6)]
    dur = 16.0

    def f(cr, t):
        base(cr, pitch)
        tag(cr, "DAILY DECISION  ·  STRIKERS")
        title(cr, t, 0, RV - 0.05, ["CUTBACK IS COMING.", "WHERE DO *YOU* GO?"])
        title(cr, t, RV, 13.6, ["*B. PENALTY SPOT.*", "LET THEM RUN PAST YOU."], size=70)
        # zones
        stA = RED if t > 11.6 else WHITE
        stC = RED if t > 11.6 else WHITE
        stB = GREEN if t > RV else WHITE
        zone(cr, view, 38.2, 5.2, "A", stA, t, FZ, 13.6)
        zone(cr, view, 34, 11.3, "B", stB, t, FZ, 13.6)
        zone(cr, view, 29.0, 4.2, "C", stC, t, FZ, 13.6)
        if t > 11.6:
            arrow(cr, view, (51.0, 2.7), (29.6, 4.0), RED, t, 11.6, 13.6, dashed=True, width=6)
        for e in ents.values():
            draw_dot(cr, view, e, t)
        draw_ball(cr, view, ball, t)
        for (zx, zy, zl, zc) in ((38.2, 5.2, "A", stA), (34, 11.3, "B", stB), (29.0, 4.2, "C", stC)):
            zone(cr, view, zx, zy, zl, zc, t, FZ, 13.6, only_badge=True)
        mark(cr, view, 34, 11.3, True, t, RV + 0.1, 13.6)
        mark(cr, view, 38.2, 5.2, False, t, 11.6, 13.6)
        mark(cr, view, 29.0, 4.2, False, t, 11.6, 13.6)
        stamp(cr, t, RV + 2.5, RV + 3.6, "GOAL", LIME, cy=PY0 + 520)
        timer(cr, t, T0, cy=PY0 + PH - 150, k=0.85)
        note(cr, "Animated illustration")
        caption(cr, t, 0.2, FZ, "You're the *striker* (yellow).")
        caption(cr, t, FZ, RV - 0.05, "A *Near post*  ·  B *Penalty spot*  ·  C *Far post*")
        caption(cr, t, RV + 0.1, 9.4, "Defenders sprint towards their goal line.")
        caption(cr, t, 9.4, 11.6, "The space opens *behind them*. Arrive late.")
        caption(cr, t, 11.6, 13.6, "A is crowded. He *can't reach* C from the byline.")
        end_card(cr, t, 13.6, 99, ["DID YOU", "*GET IT?*"],
                 ["Send this to your *winger*.", "8 situations for your position:", "*free test, link in bio*"])

    ev = [(0.1, "whoosh"), (FZ, "thud")] + [(T0 + i, "tick") for i in range(3)] + \
         [(RV, "ding"), (RV + 1.25, "whoosh"), (RV + 2.05, "kick"), (RV + 2.45, "net"), (11.6, "buzz"), (13.6, "pop")]
    return "v1_cutback", dur, f, ev, [(FZ, RV)]


# ===================== V2 Dybala =====================
def v2():
    view = View(14, 54, -3, True)
    pitch = draw_pitch(view)
    B = 7.0  # part B start
    dur = 15.0

    def ents_at(t):
        if t < B:
            Y = Entity(YEL, [(0, 34, 22)], "YOU")
            D = Entity(RED, [(0, 34, 13), (1.4, 34, 14), (3.5, 34.4, 20.6)], "DEF")
            M = Entity(BLUE, [(0, 19, 26.5)])
            ball = [(0, 19.6, 26.1), (0.4, 19.6, 26.1), (1.3, 33.4, 23.9), (1.7, 33.6, 22.6), (2.4, 33.8, 22.4),
                    (2.5, 33.8, 22.4), (3.1, 34.0, 21.9), (3.3, 34.0, 21.9), (3.65, 34.2, 21.2), (4.1, 41.5, 26)]
        else:
            u = B
            Y = Entity(YEL, [(0, 34, 23)], "DYBALA-STYLE")
            D = Entity(RED, [(u, 34, 13), (u + 1.4, 34, 14), (u + 2.6, 34.3, 17.6)], "DEF")
            M = Entity(BLUE, [(0, 19, 26.5)])
            ball = [(u, 19.6, 26.1), (u + 0.4, 19.6, 26.1), (u + 1.3, 33.4, 23.9), (u + 1.55, 35.3, 22.3),
                    (u + 1.9, 35.5, 22.0), (u + 2.35, 31.2, -0.6)]
        return [M, D, Y], ball

    def f(cr, t):
        base(cr, pitch)
        tag(cr, "THINK LIKE A PRO  ·  STRIKERS")
        title(cr, t, 0, B - 0.05, ["STOP TAKING *3 TOUCHES*", "BEFORE YOU SHOOT."], size=66)
        title(cr, t, B, 13.0, ["*DYBALA-STYLE:*", "SET IT. SHOOT."], size=74)
        es, ball = ents_at(t)
        if t >= B:
            # body-open indicator
            sx, sy = view.p(34, 23)
            al = fade(t, B + 0.3, B + 2.0)
            if al > 0:
                arrow(cr, view, (34, 23), (32.5, 18.5), LIME, t, B + 0.3, B + 2.0, width=7)
        for e in es:
            draw_dot(cr, view, e, t)
        draw_ball(cr, view, ball, t)
        # touch counter
        if t < B:
            n = sum(1 for x in (1.6, 2.45, 3.2) if t >= x)
            col = RED if n >= 3 else WHITE
            if 1.5 < t < B:
                caption_counter(cr, f"TOUCHES: {n}", col)
            stamp(cr, t, 3.7, B - 0.1, "BLOCKED", RED, cy=PY0 + 520)
        else:
            if B + 1.5 < t < 13:
                caption_counter(cr, "TOUCHES: 1", GREEN)
            stamp(cr, t, B + 2.4, B + 3.6, "GOAL", LIME, cy=PY0 + 520)
        note(cr, "Animated illustration")
        caption(cr, t, 0.2, 3.6, "Touch. Touch. Touch...")
        caption(cr, t, 3.6, B - 0.05, "Every extra touch gives the defender *one more step*.")
        caption(cr, t, B + 0.1, B + 1.9, "Body *open to goal* before the ball arrives.")
        caption(cr, t, B + 1.9, B + 4.0, "*One touch* to set it. Then shoot.")
        caption(cr, t, B + 4.0, 13.0, "Fewer touches = less time for the defender.")
        end_card(cr, t, 13.0, 99, ["SET IT.", "*SHOOT.*"],
                 ["*Follow* for part 2.", "More striker habits:", "*link in bio*"])

    ev = [(0.4, "whoosh"), (1.6, "pop"), (2.45, "pop"), (3.2, "pop"), (3.65, "kick"), (3.7, "buzz"),
          (B + 0.4, "whoosh"), (B + 1.55, "pop"), (B + 1.9, "kick"), (B + 2.35, "net"), (B + 2.4, "ding"), (13.0, "pop")]
    return "v2_dybala", dur, f, ev, []


def caption_counter(cr, text, col):
    set_font(cr, 44)
    ext = TE(cr, text)
    x = W - 60 - ext.x_advance - 300
    x = W / 2 - ext.x_advance / 2
    y = PY0 + PH - 40
    cr.set_source_rgba(0, 0, 0, 0.6)
    rrect(cr, x - 20, y - 46, ext.x_advance + 40, 62, 14)
    cr.fill()
    cr.set_source_rgb(*col)
    cr.move_to(x, y)
    cr.show_text(text)


# ===================== V3 Find the free player =====================
def v3():
    view = View(0, 68, 0, True)
    pitch = draw_pitch(view)
    S, V, RV = 1.9, 3.4, 6.4  # show, vanish, reveal
    dur = 14.0
    reds = [(34, 2), (14, 15), (28, 15), (40, 15), (54, 15), (14, 27), (27, 27), (41, 27), (54, 27), (27, 38), (41, 38)]
    blues = {"A": (9, 17), "B": (21, 21), "C": (34, 12.5)}
    others = [(18, 40), (40, 35), (60, 18), (62, 34), (6, 34)]

    def f(cr, t):
        base(cr, pitch)
        tag(cr, "FIND THE FREE PLAYER  ·  NORMAL")
        title(cr, t, 0, RV - 0.05, ["YOU HAVE *1.5 SECONDS.*", "FIND THE FREE PLAYER."], size=66)
        title(cr, t, RV, 11.6, ["*B. BETWEEN THE LINES.*"], size=70)
        visible = (S <= t < V) or t >= RV
        if visible:
            for (x, y) in reds:
                draw_dot(cr, view, Entity(RED, [(0, x, y)], "GK" if (x, y) == (34, 2) else None), t)
            for (x, y) in others:
                draw_dot(cr, view, Entity(BLUE, [(0, x, y)]), t)
            for k, (x, y) in blues.items():
                draw_dot(cr, view, Entity(BLUE, [(0, x, y)], k), t)
            draw_ball(cr, view, [(0, 18.8, 38.6)], t)
        if S <= t < V:
            # draining bar
            frac = 1 - (t - S) / (V - S)
            cr.set_source_rgba(1, 1, 1, 0.2)
            rrect(cr, 140, PY0 + 30, 800, 22, 11)
            cr.fill()
            cr.set_source_rgb(*LIME)
            rrect(cr, 140, PY0 + 30, 800 * frac, 22, 11)
            cr.fill()
        if V <= t < RV:
            for k, (x, y) in blues.items():
                sx, sy = view.p(x, y)
                badge(cr, sx, sy, k, WHITE, 1.0, r=30)
            timer(cr, t, V)
        if t >= RV:
            arrow(cr, view, (18.8, 38.6), (21, 23.5), LIME, t, RV + 0.2, 11.6, dashed=True, width=7)
            sx, sy = view.p(*blues["B"])
            cr.set_source_rgba(*LIME, 0.9 * fade(t, RV, 11.6))
            cr.set_line_width(6)
            cr.arc(sx, sy, 5 * view.s, 0, 2 * math.pi)
            cr.stroke()
            mark(cr, view, *blues["B"], True, t, RV + 0.1, 11.6)
            mark(cr, view, *blues["A"], False, t, 9.0, 11.6)
            mark(cr, view, *blues["C"], False, t, 9.0, 11.6)
        if t < S:
            dim(cr, t, -1, S, 0.5)
            stamp(cr, t, 0.9, S, "READY?", LIME, cy=PY0 + PH / 2, rot=0, size=100)
        note(cr, "Animated illustration")
        caption(cr, t, 0.2, S, "Look at the whole pitch. *Ready?*")
        caption(cr, t, S, V, "*Scan.*", size=60)
        caption(cr, t, V, RV - 0.05, "Where was the free player? *A, B or C?*")
        caption(cr, t, RV + 0.1, 9.0, "Nobody near him + a *clear passing lane*.")
        caption(cr, t, 9.0, 11.6, "A: full-back on him. C: *two centre-backs*.")
        end_card(cr, t, 11.6, 99, ["TRY", "*HARD MODE.*"],
                 ["1.2 seconds per board.", "Free scanning test:", "*link in bio*"])

    ev = [(0.9, "pop"), (S, "whoosh"), (V, "thud")] + [(V + i, "tick") for i in range(3)] + \
         [(RV, "ding"), (9.0, "buzz"), (11.6, "pop")]
    return "v3_free_player", dur, f, ev, [(S, RV)]


# ===================== V4 Amateur vs Analyst =====================
def v4():
    view = View(8, 56, -3, True)
    pitch = draw_pitch(view)
    B = 6.6
    dur = 16.0

    def f(cr, t):
        base(cr, pitch)
        tag(cr, "AMATEUR vs ANALYST  ·  STRIKERS")
        title(cr, t, 0, 13.4, ["WHERE DOES", "THE *STRIKER* STAND?"], size=70)
        M = Entity(BLUE, [(0, 30, 31.5)], "MID")
        FB = Entity(RED, [(0, 16, 16.5)])
        GK = Entity(RED, [(0, 34, 1.5)], "GK")
        if t < B:
            CB = Entity(RED, [(0, 28, 17), (2.7, 28, 17), (3.3, 29, 22.3)], "CB")
            Y = Entity(YEL, [(0, 29, 24)], "AMATEUR")
            ball = [(0, 30.6, 31.1), (2.6, 30.6, 31.1), (3.3, 29.3, 23.0), (3.5, 29.3, 23.0), (4.2, 33, 28)]
            vision_cone(cr, view, 28, 17, 80, t, 0.3, 2.7, spread=30, length=17)
            for e in (M, FB, GK, CB, Y):
                draw_dot(cr, view, e, t)
            draw_ball(cr, view, ball, t)
            stamp(cr, t, 3.4, B - 0.1, "INTERCEPTED", RED, cy=PY0 + 650, size=84)
            banner(cr, "AMATEUR", RED)
        else:
            CB = Entity(RED, [(0, 28, 17)], "CB")
            Y = Entity(YEL, [(0, 22.5, 16.6), (B + 2.6, 22.5, 16.6), (B + 3.4, 24.5, 8.5)], "ANALYST")
            ball = [(0, 30.6, 31.1), (B + 2.6, 30.6, 31.1), (B + 3.4, 24.8, 9.0), (B + 3.6, 24.8, 9.0),
                    (B + 4.0, 32.0, -0.6)]
            # head turn: cone swings from ball to striker and back
            ang = 80
            if B + 1.2 < t < B + 2.4:
                u = math.sin(math.pi * (t - (B + 1.2)) / 1.2)
                ang = 80 + u * 130
            vision_cone(cr, view, 28, 17, ang, t, B + 0.2, B + 3.0, spread=30, length=17)
            for e in (M, FB, GK, CB, Y):
                draw_dot(cr, view, e, t)
            draw_ball(cr, view, ball, t)
            stamp(cr, t, B + 4.0, B + 5.2, "GOAL", LIME, cy=PY0 + 560)
            banner(cr, "ANALYST", LIME)
        note(cr, "Animated illustration")
        caption(cr, t, 0.2, 3.3, "The amateur stands where the defender *can see him*.")
        caption(cr, t, 3.3, B - 0.05, "Easy interception.")
        caption(cr, t, B + 0.1, B + 2.6, "The analyst stands on his *blind side*.")
        caption(cr, t, B + 2.6, B + 4.6, "He can't watch the striker *and* the ball.")
        caption(cr, t, B + 4.6, 13.4, "Pass in behind. *Through on goal.*")
        end_card(cr, t, 13.4, 99, ["WHICH ONE", "*ARE YOU?*"],
                 ["Fan, Player or Analyst?", "Free 3-minute test:", "*link in bio*"])

    ev = [(2.65, "whoosh"), (3.35, "thud"), (3.4, "buzz"), (B, "pop"), (B + 2.65, "whoosh"), (B + 3.6, "kick"),
          (B + 4.0, "net"), (B + 4.0, "ding"), (13.4, "pop")]
    return "v4_amateur_vs_analyst", dur, f, ev, []


def banner(cr, text, col):
    set_font(cr, 40)
    ext = TE(cr, text)
    x = PX0 + 24
    y = PY0 + 26
    cr.set_source_rgb(*col)
    rrect(cr, x, y, ext.x_advance + 40, 60, 14)
    cr.fill()
    cr.set_source_rgb(0.05, 0.05, 0.05)
    cr.move_to(x + 20, y + 44)
    cr.show_text(text)


# ===================== V5 CB under press =====================
def v5():
    view = View(0, 68, 0, False)  # own goal at bottom
    pitch = draw_pitch(view)
    FZ, T0, RV = 2.3, 3.7, 6.7
    dur = 16.6

    def f(cr, t):
        base(cr, pitch)
        tag(cr, "DAILY DECISION  ·  CENTRE-BACKS")
        title(cr, t, 0, RV - 0.05, ["STRIKER'S PRESSING YOU.", "*A, B OR C?*"], size=70)
        title(cr, t, RV, 13.9, ["*B. PLAY AWAY*", "*FROM THE PRESSURE.*"], size=70)
        ents = [
            Entity(YEL, [(0, 24, 14)], "YOU"),
            Entity(BLUE, [(0, 44, 13), (RV + 0.8, 44, 13), (RV + 2.4, 45, 26)], "CB"),
            Entity(BLUE, [(0, 34, 24)], "6"),
            Entity(RED, [(0, 34, 26.5), (9.3, 34, 26.5), (10.0, 31, 21.5)]),
            Entity(RED, [(0, 28, 31), (FZ, 26.4, 19.6), (RV, 26.4, 19.6), (RV + 1.0, 30, 16.5)]),
            Entity(BLUE, [(0, 34, 49.5)], "9"),
            Entity(RED, [(0, 30, 47.5)]), Entity(RED, [(0, 38, 47.5)]),
            Entity(BLUE, [(0, 6, 22)]), Entity(RED, [(0, 10, 31)]),
            Entity(BLUE, [(0, 62, 22)]), Entity(RED, [(0, 58, 31)]),
            Entity(BLUE, [(0, 34, 2.5)], "GK"),
        ]
        stA = RED if t > 9.3 else (WHITE if t < RV else (0.7, 0.7, 0.7))
        stB = GREEN if t >= RV else WHITE
        stC = RED if t > 11.6 else (WHITE if t < RV else (0.7, 0.7, 0.7))
        arrow(cr, view, (24, 14), (33, 22.5), stA, t, FZ, 13.9, label="A")
        arrow(cr, view, (24, 14), (42.5, 13), stB, t, FZ, 13.9, label="B")
        arrow(cr, view, (24, 14), (33.5, 47), stC, t, FZ, 13.9, label="C", dashed=True)
        for e in ents:
            draw_dot(cr, view, e, t)
        ball = [(0, 24.6, 14.5), (RV, 24.6, 14.5), (RV + 0.8, 43.6, 13.4), (RV + 2.4, 44.6, 25.4)]
        if 9.3 <= t < 11.6:
            ball = [(9.3, 24.6, 14.5), (9.9, 31.6, 21.0)]
        if 11.6 <= t < 13.9:
            ball = [(11.6, 24.6, 14.5), (12.6, 33.6, 46.5), (13.0, 36, 44)]
        draw_ball(cr, view, ball, t)
        mark(cr, view, 42.5, 13, True, t, RV + 0.1, 13.9)
        mark(cr, view, 33, 22.5, False, t, 9.9, 13.9)
        mark(cr, view, 33.5, 46, False, t, 12.6, 13.9)
        timer(cr, t, T0, cx=250, cy=PY0 + 175, k=0.8)
        note(cr, "Animated illustration")
        caption(cr, t, 0.2, FZ, "You're the *left centre-back* (yellow).")
        caption(cr, t, FZ, RV - 0.05, "Your 6 is *marked*. Your partner is *free*.")
        caption(cr, t, RV + 0.1, 9.3, "One striker *can't cover* two centre-backs.")
        caption(cr, t, 9.3, 11.6, "A: their man steps in and *intercepts*.")
        caption(cr, t, 11.6, 13.9, "C: a 50/50 header you'll *usually lose*.")
        end_card(cr, t, 13.9, 99, ["HOW MANY", "*WOULD YOU GET?*"],
                 ["8 situations for your position.", "Free, 3 minutes:", "*link in bio*"])

    ev = [(0.2, "whoosh"), (FZ, "thud")] + [(T0 + i, "tick") for i in range(3)] + \
         [(RV, "ding"), (RV + 0.05, "whoosh"), (9.35, "whoosh"), (9.9, "buzz"), (11.65, "whoosh"), (12.6, "buzz"),
          (13.9, "pop")]
    return "v5_cb_press", dur, f, ev, [(FZ, RV)]


# ===================== V6 3v2 =====================
def v6():
    view = View(0, 68, 0, True)
    pitch = draw_pitch(view)
    FZ, T0, RV = 2.1, 3.5, 6.5
    dur = 16.2

    def f(cr, t):
        base(cr, pitch)
        tag(cr, "WHAT HAPPENS NEXT?  ·  ATTACKERS")
        title(cr, t, 0, RV - 0.05, ["3 v 2.", "*WHAT DO YOU DO?*"], size=76)
        title(cr, t, RV, 13.9, ["*C. DRIVE AT HIM.*", "MAKE HIM CHOOSE."], size=72)
        ents = [
            Entity(YEL, [(0, 34, 44), (FZ, 34, 31), (RV, 34, 31), (RV + 1.2, 30.5, 23)], "YOU"),
            Entity(BLUE, [(0, 15, 42), (FZ, 16, 29), (RV, 16, 29), (RV + 1.6, 17, 20), (RV + 2.3, 17.5, 15)]),
            Entity(BLUE, [(0, 53, 42), (FZ, 52, 29), (RV, 52, 29), (RV + 2.0, 50, 19)]),
            Entity(RED, [(0, 25, 26), (FZ, 26.5, 21.5), (RV, 26.5, 21.5), (RV + 1.2, 29, 22)]),
            Entity(RED, [(0, 43, 26), (FZ, 41.5, 21.5), (RV, 41.5, 21.5), (RV + 2.0, 40, 18)]),
            Entity(RED, [(0, 34, 1.6), (RV + 2.0, 34, 1.6), (RV + 2.5, 32, 2.2)], "GK"),
        ]
        ball = [(0, 34.6, 43.4), (FZ, 34.6, 30.4), (RV, 34.6, 30.4), (RV + 1.2, 30.9, 22.4), (RV + 1.25, 30.9, 22.4),
                (RV + 1.8, 17.6, 19.6), (RV + 2.3, 18.0, 14.6), (RV + 2.45, 18.0, 14.6), (RV + 2.85, 36.6, -0.6)]
        g = (0.7, 0.7, 0.7)
        cA = WHITE if t < RV else (RED if t > 11.8 else g)
        cB = WHITE if t < RV else (RED if t > 11.8 else g)
        cC = WHITE if t < RV else GREEN
        if t < RV or t > 11.8:
            arrow(cr, view, (34, 31), (34, 3), cA, t, FZ, 13.9, label="A", dashed=True)
            arrow(cr, view, (34, 31), (17, 29), cB, t, FZ, 13.9, label="B")
        arrow(cr, view, (34, 31), (28, 23.2), cC, t, FZ, RV + 1.0, label="C", width=11)
        for e in ents:
            draw_dot(cr, view, e, t)
        draw_ball(cr, view, ball, t)
        if FZ <= t < RV:
            set_font(cr, 34)
        mark(cr, view, 28, 23.2, True, t, RV + 0.1, RV + 1.0)
        mark(cr, view, 34, 6, False, t, 11.8, 13.9)
        mark(cr, view, 20, 29, False, t, 11.8, 13.9)
        stamp(cr, t, RV + 2.9, RV + 4.0, "GOAL", LIME, cy=PY0 + 520)
        timer(cr, t, T0, cy=PY0 + PH - 150, k=0.85)
        note(cr, "Animated illustration")
        caption(cr, t, 0.2, FZ, "Counter-attack. *3 v 2*. You have the ball.")
        caption(cr, t, FZ, RV - 0.05, "A *shoot*  ·  B *pass now*  ·  C *drive at a defender*")
        caption(cr, t, RV + 0.1, 9.4, "Drive at a defender. *Make him choose.*")
        caption(cr, t, 9.4, 11.8, "He steps up? Play the runner *he just left*.")
        caption(cr, t, 11.8, 13.9, "A wastes the 3v2. B: they both *shift across*.")
        end_card(cr, t, 13.9, 99, ["SEND THIS TO", "*YOUR WINGER.*"],
                 ["Train decisions like this:", "*free test, link in bio*"])

    ev = [(0.1, "whoosh"), (FZ, "thud")] + [(T0 + i, "tick") for i in range(3)] + \
         [(RV, "ding"), (RV + 1.25, "whoosh"), (RV + 2.45, "kick"), (RV + 2.85, "net"), (11.8, "buzz"), (13.9, "pop")]
    return "v6_3v2", dur, f, ev, [(FZ, RV)]


# ===================== V7 Shoot or pass =====================
def v7():
    view = View(14, 54, -3, True)
    pitch = draw_pitch(view)
    FZ, RV = 2.0, 4.6
    dur = 11.6

    def f(cr, t):
        base(cr, pitch)
        tag(cr, "SHOOT OR PASS?  ·  STRIKERS")
        ents = [
            Entity(YEL, [(0, 21, 22), (FZ, 27, 9.5)], "YOU"),
            Entity(BLUE, [(0, 41, 19), (FZ, 37.5, 8.5), (RV, 37.5, 8.5), (RV + 0.5, 36.5, 7.2)]),
            Entity(RED, [(0, 34, 1.6), (FZ, 29.2, 6.0), (RV, 29.2, 6.0), (RV + 0.6, 28.6, 7.0)], "GK"),
            Entity(RED, [(0, 22, 27), (FZ, 26, 15.5), (RV, 26, 15.5), (RV + 0.8, 27, 12.5)]),
        ]
        ball = [(0, 21.6, 21.4), (FZ, 27.5, 9.0), (RV, 27.5, 9.0), (RV + 0.5, 36.2, 7.6), (RV + 0.6, 36.2, 7.6),
                (RV + 0.95, 34.6, -0.6)]
        for e in ents:
            draw_dot(cr, view, e, t)
        draw_ball(cr, view, ball, t)
        if FZ <= t < RV:
            timer(cr, t, FZ + 0.6, dur=2.0, cy=PY0 + PH - 140, k=0.8)
        title(cr, t, RV, 99, ["*PASS.*", "HE COMMITTED."], size=84)
        title(cr, t, 0, RV - 0.05, ["*SHOOT*", "OR PASS?"], size=92)
        stamp(cr, t, RV + 1.0, RV + 2.2, "GOAL", LIME, cy=PY0 + 560)
        note(cr, "Animated illustration")
        caption(cr, t, 0.2, FZ, "You're through. The keeper *comes out*.")
        caption(cr, t, FZ, RV - 0.05, "*2 seconds.* Decide.")
        caption(cr, t, RV + 0.1, 8.4, "Keeper commits to you = *goal is open*.")
        caption(cr, t, 8.4, 99, "Tag the striker who *always shoots*.")

    ev = [(0.1, "whoosh"), (FZ, "thud"), (FZ + 0.6, "tick"), (FZ + 1.6, "tick"), (RV, "ding"), (RV + 0.05, "whoosh"),
          (RV + 0.6, "kick"), (RV + 0.95, "net")]
    return "v7_shoot_or_pass", dur, f, ev, [(FZ, RV)]


ALL = [v1, v2, v3, v4, v5, v6, v7]
