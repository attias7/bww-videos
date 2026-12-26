"""Short animated Reels, batch 2 (Dec 23-29 2026). Two templates on top of engine.py:
decision(): A/B/C question -> 3 s countdown -> answer plays out -> why the others fail
twohalf():  the wrong way -> the right way"""
import engine
from engine import *
from videos import base, banner

G = (0.7, 0.7, 0.7)


def ttl(cr, t, t0, t1, lines, size=72):
    set_font(cr, size)
    w = max(TE(cr, l.replace("*", "")).x_advance for l in lines)
    size = min(size, size * 950 / w)
    title(cr, t, t0, t1, lines, size=size, cy=322)


def tracks(players, start, moves, t0, key_from=0):
    out = []
    for k, (col, lab, pos) in players.items():
        kf = [(t0, *pos)] + [(t0 + d, x, y) for d, x, y in moves.get(k, [])]
        out.append(Entity(col, kf, lab))
    return out


def decision(name, tagtxt, question, answer, view, players, ball, main, opts, correct, wrongs, caps, win, end,
             timerpos=(W / 2, PY0 + PH - 120), opening="whoosh", stampy=PY0 + PH - 100):
    """players {k:(color,label,start,freeze)}; ball (start,freeze); main {k:[(dt,x,y)],'ball':[..]};
    opts {L:(from,to)}; wrongs [(L, moves, caption, stamp|None, dt_sfx)]; caps [intro, options, why1, why2]; win (dt,text,color,sfx)"""
    FZ, T0, RV, W1 = 2.0, 3.0, 6.0, 9.3
    step = 2.3 if len(wrongs) > 1 else 3.2
    E = W1 + step * len(wrongs)
    dur = E + 2.4
    pitch = draw_pitch(view)
    fz = {k: (c, l, f) for k, (c, l, s, f) in players.items()}

    def phase(t):
        for i, w in enumerate(wrongs):
            if W1 + i * step <= t:
                cur = (W1 + i * step, w[1])
        if t < W1:
            es = [Entity(c, [(0, *s), (FZ, *f), (RV, *f)] + [(RV + d, x, y) for d, x, y in main.get(k, [])], l)
                  for k, (c, l, s, f) in players.items()]
            b = [(0, *ball[0]), (FZ, *ball[1]), (RV, *ball[1])] + [(RV + d, x, y) for d, x, y in main["ball"]]
        else:
            t0, mv = cur
            es = tracks(fz, None, mv, t0 + 0.35)
            b = [(t0 + 0.35, *ball[1])] + [(t0 + 0.35 + d, x, y) for d, x, y in mv.get("ball", [])]
        return es, b

    def f(cr, t):
        base(cr, pitch)
        tag(cr, tagtxt)
        ttl(cr, t, -0.5, RV - 0.05, question)
        ttl(cr, t, RV, E, answer)
        active = None
        for i, w in enumerate(wrongs):
            if W1 + i * step <= t < W1 + (i + 1) * step:
                active = w[0]
        tips = []
        for L, (a, b) in opts.items():
            if t < RV:
                c = WHITE
            elif t < W1:
                if L != correct:
                    continue
                c = GREEN
            else:
                if L != active:
                    continue
                c = RED
            t1 = RV + 1.0 if (L == correct and t >= RV) else E
            arrow(cr, view, a, b, c, t, FZ, t1, width=9)
            tips.append((L, b, c, t1))
        es, b = phase(t)
        for e in es:
            draw_dot(cr, view, e, t)
        draw_ball(cr, view, b, t)
        for L, b_, c, t1 in tips:
            al = fade(t, FZ, t1, 0.15)
            if al > 0:
                badge(cr, *view.p(*b_), L, c, al, r=30)
        mark(cr, view, *opts[correct][1], True, t, RV + 0.1, RV + 1.3)
        for i, w in enumerate(wrongs):
            s = W1 + i * step
            mark(cr, view, *opts[w[0]][1], False, t, s + 0.35 + w[4], s + step)
            if w[3]:
                stamp(cr, t, s + 0.45 + w[4], s + step, w[3], RED, cy=stampy, size=84)
        stamp(cr, t, RV + win[0], W1 - 0.05, win[1], LIME, cy=stampy, size=92)
        timer(cr, t, T0, cx=timerpos[0], cy=timerpos[1], k=0.8)
        note(cr, "Animated illustration")
        caption(cr, t, -0.5, FZ, caps[0])
        caption(cr, t, FZ, RV - 0.05, caps[1], size=46)
        caption(cr, t, RV + 0.05, RV + 1.7, caps[2])
        caption(cr, t, RV + 1.7, W1, caps[3])
        for i, w in enumerate(wrongs):
            caption(cr, t, W1 + i * step, W1 + (i + 1) * step, w[2])
        end_card(cr, t, E, 99, *end)

    ev = [(0.05, opening), (FZ, "thud")] + [(T0 + i, "tick") for i in range(3)] + [(RV, "ding"), (RV + 0.1, "whoosh")]
    ev += [(RV + d, k) for d, k in win[3]]
    for i, w in enumerate(wrongs):
        s = W1 + i * step + 0.35
        ev += [(s, "whoosh"), (s + w[4], "buzz")]
    ev.append((E, "pop"))
    return name, dur, f, ev, [(FZ, RV)]


def twohalf(name, tagtxt, titles, view, first, second, caps, banners, stamps, sfxs, end, cones=None, B=6.2, E=12.2, stampy=PY0 + PH - 100):
    """first/second = (players {k:(color,label,start)}, moves {k:[(dt,x,y)],...}, ball_start)"""
    dur = E + 2.4
    pitch = draw_pitch(view)

    def f(cr, t):
        base(cr, pitch)
        tag(cr, tagtxt)
        ttl(cr, t, -0.5, B - 0.05, titles[0])
        ttl(cr, t, B, E, titles[1])
        half, t0 = (first, 0) if t < B else (second, B)
        if cones:
            cones(cr, view, t, t0)
        for e in tracks(half[0], None, half[1], t0):
            draw_dot(cr, view, e, t)
        draw_ball(cr, view, [(t0, *half[2])] + [(t0 + d, x, y) for d, x, y in half[1]["ball"]], t)
        banner(cr, banners[0 if t < B else 1], RED if t < B else LIME)
        d, s = stamps[0]
        stamp(cr, t, d, B - 0.05, s, RED, cy=stampy, size=92)
        d, s = stamps[1]
        stamp(cr, t, B + d, E, s, LIME, cy=stampy, size=92)
        note(cr, "Animated illustration")
        for a, b, c in caps:
            caption(cr, t, a, b, c)
        end_card(cr, t, E, 99, *end)

    ev = [(0.05, "whoosh")] + sfxs + [(B, "pop"), (E, "pop")]
    return name, dur, f, ev, []


def r1():
    v = View(28, 68, -3)
    return decision(
        "us_s08_fullback_2v1", "DAILY DECISION  ·  FULL-BACKS", ["TWO AGAINST YOU.", "*WHAT DO YOU DO?*"],
        ["*B. SLOW THEM DOWN.*", "BUY TIME FOR HELP."], v,
        {"Y": (YEL, "YOU", (56, 10), (57.5, 11)), "W": (RED, "WINGER", (52, 26.5), (53.5, 19.5)),
         "R": (RED, None, (63, 26.5), (64.5, 21)), "CB": (BLUE, None, (41, 9), (42.5, 8.5)),
         "M": (BLUE, None, (41, 27), (44, 23)), "GK": (BLUE, "GK", (34, 1.4), (34, 1.4)),
         "ST": (RED, None, (39, 16), (39, 12.5))},
        ((52.8, 25.8), (54.4, 18.7)),
        {"Y": [(1.2, 58, 8), (2.0, 57.3, 8.5)], "W": [(1.2, 54.5, 15), (1.9, 55, 13.2)], "R": [(1.6, 64, 15)],
         "M": [(1.2, 50, 16.5), (1.9, 53.6, 13)], "ball": [(1.2, 55.2, 14.2), (1.9, 54.8, 12.4), (2.6, 47, 14)]},
        {"A": ((57.5, 11), (56, 15.4)), "B": ((57.5, 11), (58.6, 5.6)), "C": ((57.5, 11), (63.2, 16.4))}, "B",
        [("A", {"Y": [(0.5, 55, 17.2)], "W": [(1.4, 54, 17)], "R": [(0.6, 64.8, 15), (1.5, 62, 7)],
                "ball": [(0.5, 54.4, 18.7), (1.1, 63.8, 11.5), (1.5, 61.6, 6.6)]},
          "A: dive in and one pass *beats you*.", "BEATEN", 0.8),
         ("C", {"Y": [(0.8, 63.4, 17)], "R": [(0.8, 64.8, 15.5)], "W": [(1.4, 50, 8)],
                "ball": [(1.4, 50.3, 7.2)]},
          "C: now the winger *walks inside*.", None, 1.0)],
        ["You're the *full-back* (yellow).", "A *dive in*  ·  B *back off*  ·  C *follow the runner*",
         "Stay *between them*. Give ground slowly.", "Your midfielder gets back. *Now it's 2 v 2.*"],
        (2.0, "BALL WON", LIME, [(1.9, "kick")]),
        (["SEND THIS TO", "*YOUR FULL-BACK.*"], ["Would you get 8 out of 8?", "*Free test, link in bio*"]),
        timerpos=(210, PY0 + PH - 140))


def r2():
    v = View(14, 54, -3)
    pl = {"Y": (YEL, "YOU", (24, 25)), "R": (BLUE, "RUNNER", (37, 24.5)), "D": (RED, None, (34, 17)),
          "D2": (RED, None, (45, 16)), "GK": (RED, "GK", (34, 1.5))}
    return twohalf(
        "us_s09_pass_ahead", "STOP DOING THIS  ·  EVERY POSITION",
        [["STOP PASSING", "TO WHERE *HE IS.*"], ["PASS TO WHERE", "*HE'S GOING.*"]], v,
        (pl, {"R": [(1.0, 38, 21), (1.9, 39.5, 14.5), (2.8, 38.6, 20)], "D": [(1.6, 35.5, 16), (2.8, 37.4, 19)],
              "ball": [(1.0, 24.8, 24.4), (1.9, 38.2, 21), (2.8, 38.1, 20.8), (3.5, 34, 27)]}, (24.8, 24.4)),
        (pl, {"R": [(1.0, 38, 21), (2.0, 40, 12), (2.6, 39.5, 8.5)], "D": [(2.0, 36.8, 14.6), (2.8, 38, 11.2)],
              "D2": [(2.4, 43, 13)], "GK": [(2.6, 35.2, 2)],
              "ball": [(1.0, 24.8, 24.4), (2.0, 40.3, 11), (2.6, 39.6, 7.6), (3.0, 32, -0.6)]}, (24.8, 24.4)),
        [(-0.5, 1.5, "Your teammate is *already running*."), (1.5, 3.6, "Pass to his feet? He has to *stop*."),
         (3.6, 6.15, "The defender *catches up*."), (6.3, 8.4, "Aim at the *space in front* of him."),
         (8.4, 10.2, "He never slows down."), (10.2, 12.2, "Don't pass to the player. *Pass to the run.*")],
        ["WRONG", "RIGHT"], [(2.9, "TACKLED"), (3.0, "GOAL")],
        [(1.0, "kick"), (2.8, "thud"), (2.9, "buzz"), (7.2, "kick"), (8.8, "kick"), (9.2, "net"), (9.2, "ding")],
        (["SEND THIS TO", "*YOUR MIDFIELDER.*"], ["8 match situations, 3 minutes:", "*free test, link in bio*"]))


def r3():
    v = View(14, 54, 22)
    return decision(
        "us_s10_man_on_back", "DAILY DECISION  ·  MIDFIELDERS", ["MAN ON YOUR BACK.", "*A, B OR C?*"],
        ["*B. PLAY IT FIRST TIME.*", "THEN MOVE."], v,
        {"Y": (YEL, "YOU", (34, 35), (34, 39)), "M": (RED, None, (35.4, 31), (35.8, 36)),
         "F": (BLUE, "FREE", (46, 43), (46, 42)), "CB": (BLUE, None, (26, 50), (26, 50)),
         "S": (BLUE, None, (39, 27), (39, 26.5)), "R1": (RED, None, (41, 24.5), (41, 24.4)),
         "R2": (RED, None, (24, 33), (25, 34.5))},
        ((26.7, 49.2), (33.6, 40.6)),
        {"Y": [(0.5, 34, 39), (2.0, 31, 30)], "M": [(0.7, 35.5, 38), (1.6, 38, 38)], "F": [(0.6, 46, 42), (1.4, 45, 38.5)],
         "ball": [(0.55, 45.2, 42), (1.4, 44.3, 37.6), (2.1, 31.6, 29.4)]},
        {"A": ((34, 39), (34, 31.5)), "B": ((34, 39), (43.2, 41.6)), "C": ((34, 39), (28.3, 44.5))}, "B",
        [("A", {"Y": [(0.6, 34.4, 37.8)], "M": [(0.6, 33.6, 38), (1.5, 31, 42)],
                "ball": [(0.5, 34, 38.8), (1.5, 30.6, 43)]}, "A: you turn *straight into him*.", "BALL LOST", 0.7),
         ("C", {"Y": [(1.1, 29, 44)], "M": [(1.1, 30.6, 41.5)], "ball": [(1.1, 28.4, 44.8)]},
          "C: safe, but he *follows you* back.", None, 1.1)],
        ["You're the *midfielder* (yellow).", "A *turn*  ·  B *lay it off*  ·  C *carry it back*",
         "One touch to the *free man*.", "Your marker looks at the ball. *You're gone.*"],
        (2.1, "YOU'RE FREE", LIME, [(0.05, "kick"), (1.4, "kick")]),
        (["SEND THIS TO", "*YOUR MIDFIELDER.*"], ["Would you get 8 out of 8?", "*Free test, link in bio*"]),
        timerpos=(210, PY0 + PH - 330))


def r4():
    v = View(0, 40, -3)
    return decision(
        "us_s11_winger_line", "DAILY DECISION  ·  WINGERS", ["HE'S BLOCKING THE INSIDE.", "*WHERE DO YOU GO?*"],
        ["*B. DOWN THE LINE.*", "TAKE WHAT HE GIVES YOU."], v,
        {"Y": (YEL, "YOU", (7, 26), (7.5, 19)), "FB": (RED, None, (11, 13), (11, 15.5)),
         "M": (RED, None, (22, 21), (18.5, 18)), "B": (BLUE, None, (13, 27), (13, 26)),
         "S": (BLUE, None, (29, 17), (29, 14)), "CB": (RED, None, (28, 10), (28, 10)),
         "GK": (RED, "GK", (34, 1.5), (34, 1.5))},
        ((7.6, 25), (8, 18)),
        {"Y": [(0.9, 4.8, 10), (1.6, 7.5, 4.5)], "FB": [(0.9, 8, 11.5), (1.6, 9.8, 7.6)], "CB": [(1.6, 25, 5)],
         "S": [(2.1, 28, 10)], "GK": [(2.1, 31.8, 1.6)],
         "ball": [(0.9, 4.9, 8.9), (1.6, 8, 3.8), (2.15, 27.6, 9.2), (2.5, 35.6, -0.6)]},
        {"A": ((7.5, 19), (17, 15)), "B": ((7.5, 19), (4.8, 9.5)), "C": ((7.5, 19), (11.4, 23.2))}, "B",
        [("A", {"Y": [(0.8, 14, 17.2)], "FB": [(0.8, 13.6, 15)], "M": [(0.8, 16, 17.6)],
                "ball": [(0.8, 15, 16.8), (1.5, 18, 22)]}, "A: into him *and* the midfielder.", "BLOCKED", 0.9),
         ("C", {"ball": [(0.6, 12.8, 25)], "FB": [(1.4, 9.5, 17)]}, "C: safe, but you *wasted a 1v1*.", None, 0.8)],
        ["You're the *winger* (yellow).", "A *cut inside*  ·  B *down the line*  ·  C *pass back*",
         "He's standing *inside*. The line is open.", "Get past him, *cut it back*."],
        (2.55, "GOAL", LIME, [(1.6, "kick"), (2.15, "kick"), (2.5, "net")]),
        (["SEND THIS TO", "*YOUR WINGER.*"], ["Would you get 8 out of 8?", "*Free test, link in bio*"]),
        timerpos=(W - 190, PY0 + PH - 140))


def r5():
    v = View(14, 54, 22)
    com = {"CB": (BLUE, "CB", (30, 50)), "P": (RED, None, (31, 44)), "R": (RED, None, (37, 29)),
           "S": (BLUE, None, (30, 26.5)), "R2": (RED, None, (27.5, 25))}

    def cones(cr, view, t, t0):
        vision_cone(cr, view, 31, 44, -81, t, t0 + 0.2, t0 + (4.2 if t0 == 0 else 5.8), spread=17, length=16)
        if t0:
            arrow(cr, view, (32, 36), (39.6, 38), LIME, t, t0 + 0.3, t0 + 1.7, width=7)
    return twohalf(
        "us_s12_amateur_analyst_mid", "AMATEUR vs ANALYST  ·  MIDFIELDERS",
        [["WHERE DOES THE", "*MIDFIELDER* STAND?"], ["THREE STEPS", "*SIDEWAYS.*"]], v,
        ({**com, "Y": (YEL, "AMATEUR", (32.2, 36))},
         {"P": [(1.9, 31, 44), (2.6, 30.8, 45.2)], "ball": [(1.9, 30.5, 49), (2.5, 30.9, 45.8), (3.4, 27, 41)]}, (30.5, 49)),
        ({**com, "Y": (YEL, "ANALYST", (32.2, 36))},
         {"Y": [(0.4, 32.2, 36), (1.4, 40.5, 38.2), (2.9, 40.5, 38.2), (4.2, 43, 29)], "P": [(2.0, 31, 44), (3.0, 34, 43)],
          "R": [(3.0, 37.5, 31)],
          "ball": [(1.8, 30.5, 49), (2.7, 40, 39.2), (3.0, 40.6, 37), (4.2, 43.2, 27.8)]}, (30.5, 49)),
        [(-0.5, 2.0, "The amateur hides *behind the striker*."), (2.0, 3.9, "The pass *can't reach him*."),
         (3.9, 6.15, "Then he shouts for the ball."), (6.3, 8.2, "The analyst *moves out of the shadow*."),
         (8.2, 10.0, "Now there's a *clear passing lane*."), (10.0, 12.2, "Same player. Same pitch. *Now he's free.*")],
        ["AMATEUR", "ANALYST"], [(2.7, "CUT OUT"), (4.2, "FREE")],
        [(1.9, "kick"), (2.55, "thud"), (2.7, "buzz"), (6.6, "whoosh"), (8.0, "kick"), (9.2, "pop"), (10.4, "ding")],
        (["WHICH ONE", "*ARE YOU?*"], ["Fan, Player or Analyst?", "*Free test, link in bio*"]), cones=cones)


def r6():
    v = View(14, 54, -3, False)
    return decision(
        "us_s13_cb_follow_or_hold", "DAILY DECISION  ·  CENTRE-BACKS", ["STRIKER DROPS DEEP.", "*FOLLOW HIM OR HOLD?*"],
        ["*B. HOLD.*", "PASS HIM TO YOUR 6."], v,
        {"Y": (YEL, "YOU", (30, 16), (30, 16)), "ST": (RED, "9", (33.6, 18.5), (32, 24.5)),
         "CB": (BLUE, "CB", (42, 15), (42, 15)), "6": (BLUE, "6", (39, 23), (37.5, 22.5)),
         "W": (RED, "WINGER", (17, 22), (18.5, 20)), "FB": (BLUE, None, (18, 16), (19, 16)),
         "P": (RED, None, (47, 26), (47, 26)), "GK": (BLUE, "GK", (34, 1.5), (34, 1.5))},
        ((46.2, 25.7), (46.2, 25.7)),
        {"6": [(0.9, 34.4, 22.6), (1.8, 33.8, 22.8)], "ST": [(1.8, 32, 25.6)], "Y": [(1.0, 29, 14.8)],
         "ball": [(0.9, 33, 25), (1.8, 32.6, 26.6)]},
        {"A": ((30, 16), (31.2, 20.9)), "B": ((30, 16), (29, 10.8))}, "B",
        [("A", {"Y": [(0.8, 31.4, 22)], "W": [(0.6, 20, 17), (1.6, 28.5, 8.5)], "FB": [(1.6, 23.6, 11)],
                "ball": [(0.6, 46.2, 25.7), (1.5, 29.2, 8.8), (1.7, 29.4, 8), (2.05, 36, -0.6)]},
          "A: you leave a hole and the winger *runs into it*.", "GOAL", 2.05)],
        ["You're the *centre-back* (yellow).", "A *follow him*  ·  B *hold and cover the space*",
         "Your 6 is close enough to *press him*.", "He gets it with his *back to goal*. No danger."],
        (1.9, "NO WAY THROUGH", LIME, [(0.1, "kick")]),
        (["SEND THIS TO", "*YOUR CENTRE-BACK.*"], ["Would you get 8 out of 8?", "*Free test, link in bio*"]),
        timerpos=(210, PY0 + PH - 140))


def r7():
    v = View(14, 54, -3)
    pl = {"W": (BLUE, "WINGER", (50.5, 13)), "Y": (YEL, "YOU", (31.5, 13)), "CB": (RED, "CB", (34.3, 9.6)),
          "D": (RED, None, (47.5, 10.5)), "GK": (RED, "GK", (34, 1.5)), "M": (BLUE, None, (39, 21)), "R": (RED, None, (37.5, 18.5))}
    return twohalf(
        "us_s14_before_the_cross", "STOP DOING THIS  ·  STRIKERS",
        [["STOP STANDING STILL", "BEFORE *THE CROSS.*"], ["*TWO MOVEMENTS.*", "GO FAR. THEN NEAR."]], v,
        (pl, {"CB": [(1.8, 34.3, 9.6), (2.5, 35.3, 9.8)], "ball": [(1.7, 49.8, 12.2), (2.5, 36, 9.6), (3.3, 43, 24)]}, (49.8, 12.2)),
        (pl, {"Y": [(0.4, 31.5, 13), (1.3, 28.5, 11), (2.3, 37.6, 5.6)], "CB": [(0.6, 34.3, 9.6), (1.4, 30.8, 9), (2.4, 34, 7.2)],
              "ball": [(1.6, 49.8, 12.2), (2.35, 38, 5), (2.7, 32, -0.6)]}, (49.8, 12.2)),
        [(-0.5, 1.9, "You wait in the box. *He knows where you are.*"), (1.9, 3.8, "Easy clearance."),
         (3.8, 6.15, "Standing still makes you *easy to mark*."), (6.3, 7.7, "First: two steps to the *far post*."),
         (7.7, 9.4, "He follows. Now attack the *near post*."), (9.4, 12.2, "The first run moves *him*. The second is for *you*.")],
        ["WRONG", "RIGHT"], [(2.6, "CLEARED"), (2.75, "GOAL")],
        [(1.7, "kick"), (2.5, "thud"), (2.6, "buzz"), (6.6, "whoosh"), (7.6, "whoosh"), (7.8, "kick"), (8.55, "kick"),
         (8.9, "net"), (8.9, "ding")],
        (["SEND THIS TO", "*YOUR STRIKER.*"], ["8 match situations, 3 minutes:", "*free test, link in bio*"]))


ALL2 = [r1, r2, r3, r4, r5, r6, r7]
if __name__ == "__main__":
    import sys
    for i in map(int, sys.argv[1:]):
        name, dur, f, ev, duck = ALL2[i]()
        render(name, dur, f)
        finish(name, dur, ev, duck)
        print("done", name, dur, flush=True)
