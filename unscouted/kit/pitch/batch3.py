"""Short animated Reels, batch 3 (Dec 30 2026 - Jan 5 2027). Sequels to the best performers:
"Stop taking three touches", "Two against you" (full-back), "Cutback's coming" (striker), centre-back A/B/C."""
from engine import *
from batch2 import decision, twohalf

V = lambda top=True: View(14, 54, -3, top)
FREE = ["Would you get 8 out of 8?", "*Free test, link in bio*"]
FREE2 = ["8 match situations, 3 minutes:", "*free test, link in bio*"]
LEFT = (210, PY0 + PH - 112)
TOP = PY0 + 130


def q1():
    pl = {"M": (BLUE, None, (48, 25)), "D": (RED, "DEF", (37.5, 12.5)), "Y": (YEL, "YOU", (34, 21)), "GK": (RED, "GK", (34, 1.5))}
    b0 = (47.2, 24.7)
    return twohalf(
        "us_s15_first_touch_away", "STOP DOING THIS  ·  STRIKERS",
        [["STOP TAKING YOUR TOUCH", "*TOWARDS HIM.*"], ["TOUCH *AWAY* FROM HIM.", "THEN *SHOOT.*"]], V(),
        (pl, {"D": [(0.5, 37.5, 12.5), (1.5, 37.2, 15), (2.3, 37, 17)], "Y": [(1.6, 34, 21), (2.3, 35.2, 19.9)],
              "ball": [(0.5, *b0), (1.4, 34.9, 20.4), (1.6, 34.9, 20.4), (2.3, 36.4, 18.2), (3.0, 42, 25)]}, b0),
        (pl, {"D": [(0.5, 37.5, 12.5), (1.5, 37.2, 15), (2.4, 35, 17)], "Y": [(1.5, 34, 21), (2.3, 30.6, 19)], "GK": [(2.3, 32.8, 1.9)],
              "ball": [(0.5, *b0), (1.4, 34.6, 20.4), (2.1, 30.9, 17.8), (2.6, 30.9, 17.8), (3.0, 36.8, -0.6)]}, b0),
        [(-0.5, 1.6, "Where does your *first touch* go?"), (1.6, 3.7, "Towards the defender? *It's his ball.*"),
         (3.7, 6.15, "You did the *hard part* for him."), (6.3, 8.2, "Let it run *across your body*."),
         (8.2, 10.0, "One touch *away from him*. Shoot."), (10.0, 12.2, "Your first touch should make *space for the shot*.")],
        ["WRONG", "RIGHT"], [(2.5, "TACKLED"), (3.05, "GOAL")],
        [(0.5, "kick"), (1.6, "pop"), (2.35, "thud"), (2.5, "buzz"), (6.7, "kick"), (7.7, "pop"), (8.8, "kick"), (9.2, "net"), (9.2, "ding")],
        (["SEND THIS TO", "*YOUR STRIKER.*"], FREE2))


def q2():
    return decision(
        "us_s16_three_v_two", "DAILY DECISION  ·  CENTRE-BACKS", ["THREE AGAINST TWO.", "*WHAT DO YOU DO?*"],
        ["*B. DROP. STAY NARROW.*", "MAKE THEM SLOW DOWN."], V(),
        {"Y": (YEL, "YOU", (30, 15), (30, 12.5)), "CB": (BLUE, "CB", (39, 14.5), (38.7, 12)),
         "C": (RED, None, (35, 27), (34.5, 20.8)), "L": (RED, None, (21.5, 25), (22, 17.5)),
         "R": (RED, None, (48, 25), (47.5, 18)), "M": (BLUE, None, (42, 27.5), (40, 26)), "GK": (BLUE, "GK", (34, 1.4), (34, 1.4))},
        ((35, 26), (34.5, 19.7)),
        {"Y": [(1.2, 31.2, 8.8), (2.0, 31.4, 8.2)], "CB": [(1.2, 37.4, 8.8), (2.0, 37.2, 8.4)], "C": [(1.2, 34.5, 17), (2.0, 34.3, 15.4)],
         "L": [(1.2, 22.5, 13.5), (2.0, 23, 11.5)], "R": [(1.2, 47, 14), (2.0, 46.5, 12)], "M": [(1.2, 38.4, 20), (2.0, 36.2, 15.2)],
         "ball": [(1.2, 34.5, 15.9), (2.0, 34.6, 14.3), (2.7, 44, 20)]},
        {"A": ((30, 12.5), (33.2, 17)), "B": ((30, 12.5), (31.4, 7)), "C": ((30, 12.5), (24.6, 15))}, "B",
        [("A", {"Y": [(0.5, 33.2, 17.6)], "L": [(0.5, 22.6, 15), (0.9, 23.3, 12.4)], "GK": [(1.0, 31.4, 2)],
                "ball": [(0.4, 34.5, 19.5), (0.9, 23.9, 11.6), (1.0, 23.9, 11.6), (1.4, 36.7, -0.6)]},
          "A: one pass and *he's through*.", "GOAL", 1.4),
         ("C", {"Y": [(0.7, 24.6, 14.6)], "C": [(0.9, 32, 14)], "GK": [(0.9, 33.2, 1.6)],
                "ball": [(0.9, 32.3, 12.9), (1.3, 36.9, -0.6)]}, "C: you just opened *the middle*.", "GOAL", 1.3)],
        ["You're the *centre-back* (yellow).", "A *step to the ball*  ·  B *drop*  ·  C *follow the runner*",
         "Protect *the middle* first. Don't jump in.", "Every second lets a teammate *get back*."],
        (2.05, "BALL WON", LIME, [(2.0, "kick")]), (["SEND THIS TO", "*YOUR CENTRE-BACK.*"], FREE), timerpos=LEFT)


def q3():
    return decision(
        "us_s17_rebound", "DAILY DECISION  ·  STRIKERS", ["YOUR TEAMMATE SHOOTS.", "*WHERE DO YOU GO?*"],
        ["*B. THE FAR POST.*", "BE FIRST TO THE REBOUND."], V(),
        {"Y": (YEL, "YOU", (36, 17.5), (36, 13.5)), "S": (BLUE, "SHOOTER", (21.5, 25), (23, 19.4)),
         "CB": (RED, None, (34, 12.5), (33.6, 10)), "CB2": (RED, None, (41.5, 13), (41.5, 10.6)),
         "M": (RED, None, (28, 23), (28.6, 20)), "GK": (RED, "GK", (34, 1.4), (32.8, 1.6))},
        ((22, 24), (23.6, 18.4)),
        {"GK": [(0.5, 35.2, 1.6)], "Y": [(1.1, 39, 6)], "CB2": [(1.2, 42, 8.4)], "CB": [(1.2, 34.6, 7.6)],
         "ball": [(0.5, 35.8, 1.9), (1.1, 38.9, 5), (1.25, 38.9, 5), (1.55, 37, -0.6)]},
        {"A": ((36, 13.5), (30.3, 5.6)), "B": ((36, 13.5), (39, 6)), "C": ((36, 13.5), (38.5, 20))}, "B",
        [("A", {"Y": [(0.9, 30.6, 6)], "GK": [(0.5, 35.2, 1.6)], "CB2": [(1.0, 39.6, 6)],
                "ball": [(0.5, 35.8, 1.9), (1.0, 38.9, 5), (1.5, 48, 14)]}, "A: the rebound goes *the other way*.", "CLEARED", 1.2),
         ("C", {"Y": [(0.9, 38.4, 19)], "GK": [(0.5, 35.2, 1.6)], "CB2": [(1.0, 39.6, 6)],
                "ball": [(0.5, 35.8, 1.9), (1.0, 38.9, 5), (1.5, 48, 14)]}, "C: you're *watching*, not scoring.", None, 1.2)],
        ["You're the *striker* (yellow).", "A *near post*  ·  B *far post*  ·  C *stay back*",
         "Low shot across goal? He often *pushes it wide*.", "Run *when he shoots*, not after the save."],
        (1.6, "GOAL", LIME, [(0.05, "kick"), (0.5, "thud"), (1.25, "kick"), (1.55, "net")]),
        (["SEND THIS TO", "*YOUR STRIKER.*"], FREE), timerpos=(W - 180, PY0 + PH - 112))


def q4():
    return decision(
        "us_s18_use_your_keeper", "DAILY DECISION  ·  CENTRE-BACKS", ["STRIKER ON YOUR HEELS.", "*A, B OR C?*"],
        ["*B. USE YOUR KEEPER.*", "HE'S YOUR SPARE MAN."], V(False),
        {"Y": (YEL, "YOU", (32, 20), (31, 12)), "ST": (RED, "9", (35, 23.5), (33.6, 15.6)),
         "CB": (BLUE, "CB", (45, 17), (46, 13)), "FB": (BLUE, None, (18, 17), (17.5, 14)),
         "W": (RED, None, (50, 25), (50, 21.5)), "W2": (RED, None, (20, 25), (21, 20)), "GK": (BLUE, "GK", (34, 1.5), (40.5, 4.8))},
        ((37, 27.5), (30.8, 10.6)),
        {"ST": [(0.9, 35.5, 9.6)], "Y": [(1.8, 27, 10)], "W": [(1.8, 49, 18)],
         "ball": [(0.8, 39.6, 5.4), (1.15, 39.8, 5.5), (1.9, 45.8, 12)]},
        {"A": ((31, 12), (35.4, 12.2)), "B": ((31, 12), (37.7, 7.4)), "C": ((31, 12), (23, 1.4))}, "B",
        [("A", {"Y": [(0.4, 32, 12.6)], "ST": [(0.5, 33.2, 13.2), (1.0, 33.6, 8.4)],
                "ball": [(0.4, 32.6, 12.2), (0.55, 33.1, 12), (1.0, 33.7, 7.4), (1.35, 31.6, -0.6)]},
          "A: you turn *straight into him*.", "GOAL", 1.35),
         ("C", {"ball": [(0.7, 22.2, -1.6)]}, "C: safe, but you *gave them a corner*.", "CORNER", 0.7)],
        ["You're the *centre-back* (yellow).", "A *turn*  ·  B *back to the keeper*  ·  C *kick it out*",
         "He's *free*, and he's wide of the goal.", "Play it early. *You keep the ball.*"],
        (1.95, "STILL YOUR BALL", LIME, [(0.05, "kick"), (1.15, "kick")]),
        (["SEND THIS TO", "*YOUR CENTRE-BACK.*"], FREE), timerpos=(W / 2, TOP), stampy=TOP)


def q5():
    pl = {"D": (RED, None, (34, 27)), "Y": (YEL, "YOU", (30, 23.5)), "GK": (RED, "GK", (34, 1.5))}
    b0 = (30.4, 22.4)
    return twohalf(
        "us_s19_shoot_early", "STOP DOING THIS  ·  STRIKERS",
        [["STOP LETTING THE KEEPER", "*GET CLOSE.*"], ["SHOOT *EARLY.*", "LOW. FAR CORNER."]], V(),
        (pl, {"Y": [(2.4, 30.6, 10)], "D": [(2.4, 33, 13)], "GK": [(1.2, 33, 3.4), (2.4, 31.7, 6.4)],
              "ball": [(2.4, 30.9, 8.9), (2.6, 31.4, 7.2), (3.3, 23, 11)]}, b0),
        (pl, {"Y": [(1.5, 30.3, 15.8)], "D": [(1.5, 33.6, 19), (2.4, 33, 16)], "GK": [(1.5, 32.6, 4)],
              "ball": [(1.5, 30.7, 14.7), (2.0, 36.9, -0.6)]}, b0),
        [(-0.5, 1.6, "You're through. *One more touch?*"), (1.6, 3.7, "The keeper *closes the angle*."),
         (3.7, 6.15, "Now there's *nothing to aim at*."), (6.3, 8.4, "Shoot while he's *still moving*."),
         (8.4, 10.2, "His feet aren't set. It's *hard to dive*."), (10.2, 12.2, "Don't wait for him. *Make him react.*")],
        ["WRONG", "RIGHT"], [(2.7, "SAVED"), (2.05, "GOAL")],
        [(2.4, "kick"), (2.6, "thud"), (2.7, "buzz"), (6.4, "whoosh"), (7.7, "kick"), (8.2, "net"), (8.2, "ding")],
        (["SEND THIS TO", "*YOUR STRIKER.*"], FREE2))


def q6():
    v = View(28, 68, -3)
    return decision(
        "us_s20_fullback_1v1", "DAILY DECISION  ·  FULL-BACKS", ["WINGER'S RUNNING AT YOU.", "*WHERE DO YOU SEND HIM?*"],
        ["*B. DOWN THE LINE.*", "KEEP HIM AWAY FROM GOAL."], v,
        {"Y": (YEL, "YOU", (56, 10.5), (58, 12.8)), "W": (RED, "WINGER", (60, 26.5), (60, 18.6)),
         "CB": (BLUE, "CB", (40.5, 10), (40.5, 9.4)), "ST": (RED, None, (39, 14.5), (38.6, 13)),
         "M": (RED, None, (49, 25), (49.5, 21.5)), "GK": (BLUE, "GK", (35, 1.4), (36, 1.4))},
        ((60, 25.4), (60, 17.5)),
        {"Y": [(0.4, 58, 12), (1.2, 61.2, 8.8), (2.0, 62.6, 6)], "W": [(1.2, 64.3, 10.4), (2.0, 65.6, 6.8)],
         "ball": [(1.2, 64.6, 9.3), (2.0, 65.3, 5.6), (2.2, 63.4, 5.4), (2.8, 67.2, 11)]},
        {"A": ((60, 18.6), (52.4, 13.4)), "B": ((60, 18.6), (64.6, 10))}, "B",
        [("A", {"Y": [(0.8, 60.6, 13.6)], "W": [(1.0, 49.4, 15.8)], "GK": [(1.0, 37, 1.6)],
                "ball": [(1.0, 48.6, 14.9), (1.15, 48.6, 14.9), (1.6, 31, -0.6)]},
          "A: inside, he can *shoot* or *pass*.", "GOAL", 1.6)],
        ["You're the *full-back* (yellow).", "A *inside*  ·  B *down the line*",
         "Stand *half a step inside*. Close that door.", "Tight angle, one option. *Block the cross.*"],
        (2.25, "BLOCKED", LIME, [(2.2, "thud")]),
        (["SEND THIS TO", "*YOUR FULL-BACK.*"], FREE), timerpos=LEFT)


def q7():
    com = {"W": (RED, "WINGER", (50, 8)), "FB": (BLUE, None, (46.6, 5.6)), "S": (RED, "9", (33, 12.4)), "B2": (BLUE, None, (24, 9)),
           "R2": (RED, None, (21.5, 14)), "GK": (BLUE, "GK", (34.5, 1.5))}
    b0 = (49.3, 8.8)

    def cones(cr, view, t, t0):
        if t0 == 0:
            vision_cone(cr, view, 38.5, 14, 27, t, 0.2, 5.8, spread=26, length=13)
        else:
            vision_cone(cr, view, 36.2, 8.8, -66, t, t0 + 0.2, t0 + 5.8, spread=74, length=13)
    return twohalf(
        "us_s21_amateur_analyst_cb", "AMATEUR vs ANALYST  ·  CENTRE-BACKS",
        [["WHERE DOES THE", "*CENTRE-BACK* STAND?"], ["BETWEEN THE MAN", "*AND THE GOAL.*"]], V(False),
        ({**com, "Y": (YEL, "AMATEUR", (38.5, 14))},
         {"S": [(1.8, 33, 12.4), (2.6, 33.4, 9.6)], "Y": [(2.2, 38.5, 14), (2.9, 36.4, 11.6)],
          "ball": [(1.8, *b0), (2.6, 33.9, 8.7), (3.0, 31.4, -0.6)]}, b0),
        ({**com, "Y": (YEL, "ANALYST", (36.2, 8.8))},
         {"S": [(1.8, 33, 12.4), (2.6, 34, 12)], "Y": [(1.8, 36.2, 8.8), (2.5, 36.8, 8.6)],
          "ball": [(1.8, *b0), (2.5, 37.8, 8.6), (3.2, 47, 22)]}, b0),
        [(-0.5, 1.7, "The amateur *only watches the ball*."), (1.7, 3.7, "The striker is *behind his back*."),
         (3.7, 6.15, "He never saw *the run*."), (6.3, 8.1, "The analyst stands *goal side*."),
         (8.1, 10.0, "He sees *the ball and the man*."), (10.0, 12.2, "Can't see both? *Move until you can.*")],
        ["AMATEUR", "ANALYST"], [(3.05, "GOAL"), (2.7, "CLEARED")],
        [(1.8, "kick"), (2.6, "kick"), (3.0, "net"), (3.1, "buzz"), (8.0, "kick"), (8.7, "thud"), (8.9, "ding")],
        (["WHICH ONE", "*ARE YOU?*"], ["Fan, Player or Analyst?", "*Free test, link in bio*"]), cones=cones, stampy=TOP)


ALL3 = [q1, q2, q3, q4, q5, q6, q7]
if __name__ == "__main__":
    import sys
    for i in map(int, sys.argv[1:]):
        name, dur, f, ev, duck = ALL3[i]()
        render(name, dur, f)
        finish(name, dur, ev, duck)
        print("done", name, dur, flush=True)
