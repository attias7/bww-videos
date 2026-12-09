#!/usr/bin/env python3
"""R360 TikTok week 2026-12-10..12-16 (d045..d051). Writes jobs/dNNN.json + week_2026-12-03.json."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
ACC = [255, 128, 82]
TAGS = "#contractor #kitchenremodel #bathroomremodel #remodeling #contractorlife"
OWN = "Our own remodeling company went from three in ten to five or six in ten."
CTA = "Your first tour is free. Link in bio."

def T(y, txt, col="w", size=96, dt=0.0):
    return {"type": "text", "y": y, "segs": [[txt, col]], "size": size, "dt": dt}
def N(y, txt, col="w", size=220, dt=0.0):
    return {"type": "bignum", "y": y, "text": txt, "size": size, "color": col, "dt": dt}
def C(y, txt, fill="w", col="dark", size=52, dt=0.0):
    return {"type": "chip", "y": y, "text": txt, "fill": fill, "color": col, "size": size, "dt": dt}

REAL = lambda a, b: [C(560, "REAL TALK"), T(780, a, "w", 92, 0.3), T(910, b, "w", 92, 0.5)]
OWN_S = [T(420, "OUR OWN REMODELING COMPANY", "grey", 50), N(700, "3 / 10", "w", 200),
         N(1050, "5–6 / 10", "y", 187, 1.6), T(1300, "CLOSE RATE", "grey", 50, 1.8)]
CTA_S = [T(760, "FIRST TOUR", "w", 110), T(900, "FREE.", "y", 130, 0.2),
         C(1180, "Link in bio · remodelin360.com", "y", "dark", 48, 0.6)]

POSTS = [
 dict(id="d045", date="2026-12-10", angle="pain 1", slug="lost_estimates_this_year", topic="year-end math: every estimate lost this year",
  hook_card=[("ADD UP EVERY", "dark"), ("ESTIMATE YOU", "dark"), ("LOST", "dark"), ("THIS YEAR.", "w")],
  lines=["Add up every estimate you lost this year.",
   "Ten estimates a month is a hundred twenty a year.",
   "At three in ten, you signed thirty-six.",
   "Eighty-four families said no, or said nothing.",
   "At twenty-five thousand each, that's two point one million you didn't build.",
   "Two more yeses out of ten is twenty-four more jobs.",
   "Real talk, some of those were never going to sign.",
   "But most didn't say no to you. They said no to a guess.",
   "They couldn't see what they were buying.",
   "Next year, show them their own room, finished, at the estimate.", OWN, CTA],
  scenes=[None,
   [T(560, "10 A MONTH", "grey", 64), N(780, "120", "w", 260, 0.2), T(1000, "ESTIMATES THIS YEAR", "w", 70, 0.4)],
   [T(560, "3 IN 10", "grey", 64), N(780, "36", "g", 260, 0.2), T(1000, "SIGNED", "w", 80, 0.4)],
   [N(700, "84", "r", 280), T(940, "SAID NO. OR NOTHING.", "w", 76, 0.4)],
   [T(560, "84 × $25,000", "grey", 64), N(780, "$2.1M", "r", 230, 0.2), T(1000, "BID, NOT BUILT", "w", 76, 0.4)],
   [T(560, "+2 OUT OF 10", "grey", 64), N(780, "+24", "g", 260, 0.2), T(1000, "JOBS", "w", 90, 0.4)],
   REAL("SOME WERE NEVER", "GOING TO SIGN."),
   [T(700, "THEY SAID NO", "w", 100), T(850, "TO A GUESS.", "y", 110, 0.4)],
   [T(700, "THEY COULDN'T SEE", "w", 90), T(850, "WHAT THEY BOUGHT.", "r", 90, 0.4)],
   [T(600, "THEIR OWN ROOM,", "w", 96), T(750, "FINISHED,", "y", 120, 0.3), T(900, "AT THE ESTIMATE.", "w", 88, 0.6)],
   OWN_S, CTA_S],
  caption="Add up every estimate you lost this year.\n10 a month = 120. At 3 in 10 you signed 36. 84 said no or nothing. At $25k each, $2.1M bid and not built.\nFirst tour free, link in bio."),
 dict(id="d046", date="2026-12-11", angle="pain 2", slug="bid_shown_to_a_friend", topic="they show your bid to a friend who only sees the price",
  hook_card=[("THEY SHOWED", "dark"), ("YOUR BID", "dark"), ("TO A FRIEND.", "dark"), ("YOU WEREN'T THERE.", "w")],
  lines=["They showed your bid to a friend. You weren't there.",
   "Every homeowner asks someone. A brother-in-law, a neighbor, a coworker.",
   "That person sees one thing on your PDF.",
   "Thirty-eight thousand dollars for a bathroom.",
   "\"That's crazy. My cousin did his for twenty-six.\"",
   "Your twelve-thousand difference just got explained away in one sentence.",
   "Real talk, you can't control who they ask.",
   "But you can control what they show them.",
   "A price gets judged. A finished room gets shown off.",
   "Give them their own bathroom, finished, to pass around.", OWN, CTA],
  scenes=[None,
   [T(650, "BROTHER-IN-LAW.", "w", 96), T(790, "NEIGHBOR.", "y", 110, 0.3), T(930, "COWORKER.", "y", 110, 0.5)],
   [T(700, "THEY SEE", "w", 100), T(850, "ONE THING.", "r", 120, 0.4)],
   [T(560, "BATHROOM", "grey", 64), N(780, "$38,000", "w", 190, 0.2)],
   [T(720, "\"MY COUSIN", "w", 104), T(860, "DID HIS FOR", "w", 104, 0.2), N(1080, "$26K\"", "r", 200, 0.4)],
   [N(700, "$12,000", "r", 190), T(930, "GONE IN ONE SENTENCE", "w", 72, 0.4)],
   REAL("YOU CAN'T CONTROL", "WHO THEY ASK."),
   [T(700, "YOU CONTROL", "w", 100), T(850, "WHAT THEY SHOW.", "y", 100, 0.4)],
   [T(700, "A PRICE GETS JUDGED.", "r", 78), T(850, "A ROOM GETS SHOWN OFF.", "g", 70, 0.4)],
   [T(600, "THEIR BATHROOM,", "w", 96), T(750, "FINISHED,", "y", 120, 0.3), T(900, "TO PASS AROUND.", "w", 90, 0.6)],
   OWN_S, CTA_S],
  caption="They showed your bid to a friend. You weren't there.\n$38k bathroom. \"My cousin did his for $26k.\" Your $12k difference, explained away in one sentence.\nFirst tour free, link in bio."),
 dict(id="d047", date="2026-12-12", angle="pain 3", slug="ballpark_then_vanished", topic="ballpark number on the phone, then they vanish",
  hook_card=[("THEY ASKED", "dark"), ("FOR A BALLPARK.", "dark"), ("THEN THEY", "dark"), ("VANISHED.", "w")],
  lines=["They asked for a ballpark. Then they vanished.",
   "On the phone: \"Just give me a rough number.\"",
   "You say forty to fifty thousand for the kitchen.",
   "They hear fifty. And they picture a basic kitchen.",
   "Say fifteen leads a month ask for a ballpark.",
   "Five go quiet after the number? That's sixty visits a year, gone.",
   "Real talk, some of them really can't afford it.",
   "But many just never saw what fifty thousand buys.",
   "A number with no picture sounds like a loss.",
   "Show them their own kitchen, finished, next to the number.", OWN, CTA],
  scenes=[None,
   [C(520, "ON THE PHONE", "y", "dark", 54), T(760, "\"JUST A ROUGH", "w", 104, 0.3), T(900, "NUMBER.\"", "w", 110, 0.5)],
   [T(560, "YOU SAY", "grey", 64), N(780, "$40-50K", "w", 200, 0.2)],
   [T(700, "THEY HEAR $50K.", "r", 100), T(850, "THEY PICTURE BASIC.", "w", 84, 0.4)],
   [N(700, "15", "w", 280), T(940, "BALLPARK ASKS A MONTH", "w", 72, 0.3)],
   [T(560, "5 GO QUIET A MONTH", "grey", 60), N(780, "60", "r", 260, 0.2), T(1000, "VISITS A YEAR, GONE", "w", 72, 0.4)],
   REAL("SOME REALLY", "CAN'T AFFORD IT."),
   [T(700, "MANY NEVER SAW", "w", 100), T(850, "WHAT $50K BUYS.", "y", 100, 0.4)],
   [T(700, "A NUMBER, NO PICTURE,", "w", 76), T(850, "SOUNDS LIKE A LOSS.", "r", 84, 0.4)],
   [T(600, "THEIR KITCHEN,", "w", 100), T(750, "FINISHED,", "y", 120, 0.3), T(900, "NEXT TO THE NUMBER.", "w", 78, 0.6)],
   OWN_S, CTA_S],
  caption="They asked for a ballpark. Then they vanished.\n\"$40-50k\" and they hear $50k for a basic kitchen. 5 of 15 ballpark calls go quiet = 60 visits a year you never get.\nFirst tour free, link in bio."),
 dict(id="d048", date="2026-12-13", angle="pain 2", slug="tbd_allowances", topic="TBD allowances on the bid read as blanks",
  hook_card=[("YOUR BID SAYS", "dark"), ("TBD 3 TIMES.", "dark"), ("THAT'S 3 REASONS", "dark"), ("TO WAIT.", "w")],
  lines=["Your bid says TBD three times. That's three reasons to wait.",
   "Tile allowance, TBD. Fixtures, TBD. Lighting, TBD.",
   "To you, that's normal. Selections come later.",
   "To them, it's three blanks in a thirty-thousand-dollar decision.",
   "Say each blank is worth two thousand. That's six thousand they can't picture.",
   "So they wait. And waiting is where bids go quiet.",
   "Real talk, allowances are the honest way to bid.",
   "But a blank line doesn't feel honest. It feels open-ended.",
   "People don't sign what they can't see.",
   "Show them their own bathroom, finished, with real picks in it.", OWN, CTA],
  scenes=[None,
   [T(650, "TILE: TBD", "w", 110), T(790, "FIXTURES: TBD", "w", 110, 0.3), T(930, "LIGHTING: TBD", "w", 110, 0.5)],
   [T(700, "TO YOU:", "grey", 70), T(850, "NORMAL.", "g", 130, 0.4)],
   [T(560, "TO THEM", "grey", 64), N(780, "3 BLANKS", "r", 190, 0.2), T(1000, "IN A $30K DECISION", "w", 76, 0.4)],
   [T(560, "3 × $2,000", "grey", 64), N(780, "$6,000", "r", 210, 0.2), T(1000, "THEY CAN'T PICTURE", "w", 76, 0.4)],
   [T(700, "SO THEY WAIT.", "w", 110), T(850, "BIDS GO QUIET.", "r", 104, 0.4)],
   REAL("ALLOWANCES ARE", "THE HONEST WAY."),
   [T(700, "A BLANK LINE FEELS", "w", 86), T(850, "OPEN-ENDED.", "y", 120, 0.4)],
   [T(700, "THEY DON'T SIGN", "w", 100), T(850, "WHAT THEY CAN'T SEE.", "r", 80, 0.4)],
   [T(600, "THEIR BATHROOM,", "w", 96), T(750, "FINISHED,", "y", 120, 0.3), T(900, "WITH REAL PICKS.", "w", 90, 0.6)],
   OWN_S, CTA_S],
  caption="Your bid says TBD three times. That's three reasons to wait.\nTile, fixtures, lighting: TBD. $2k each = $6k in a $30k decision they can't picture.\nFirst tour free, link in bio."),
 dict(id="d049", date="2026-12-14", angle="pain 5", slug="late_night_texts", topic="late-night 'what will it look like' texts",
  hook_card=[("\"WHAT WILL", "dark"), ("IT LOOK LIKE?\"", "dark"), ("TEXTS", "dark"), ("AT 10 PM?", "w")],
  lines=["Answering \"what will it look like\" texts at ten pm?",
   "\"Will the gray tile look too dark?\"",
   "\"Can you send a picture of one like ours?\"",
   "Say three clients text you most nights. Ten minutes each.",
   "That's thirty minutes a night. Over three hours a week.",
   "More than a hundred fifty hours a year, mostly from your couch.",
   "Real talk, good clients ask questions. That's fine.",
   "But most of these are the same question: what will it look like?",
   "Answer it once, before they ask.",
   "Show them their own bathroom, finished, at the estimate.", OWN, CTA],
  scenes=[None,
   [C(520, "10:04 PM", "y", "dark", 54), T(760, "\"GRAY TILE", "w", 110, 0.3), T(900, "TOO DARK?\"", "w", 110, 0.5)],
   [C(520, "10:17 PM", "y", "dark", 54), T(760, "\"ONE LIKE", "w", 110, 0.3), T(900, "OURS?\"", "w", 110, 0.5)],
   [T(560, "3 CLIENTS × 10 MIN", "grey", 60), N(780, "30 MIN", "r", 220, 0.2), T(1000, "A NIGHT", "w", 80, 0.4)],
   [N(700, "3.5 HRS", "r", 220), T(940, "A WEEK", "w", 90, 0.4)],
   [N(700, "150+ HRS", "r", 200), T(940, "A YEAR, FROM YOUR COUCH", "w", 66, 0.4)],
   REAL("GOOD CLIENTS", "ASK QUESTIONS."),
   [T(700, "SAME QUESTION:", "w", 100), T(850, "WHAT WILL IT LOOK LIKE?", "y", 66, 0.4)],
   [T(700, "ANSWER IT ONCE.", "w", 100), T(850, "BEFORE THEY ASK.", "g", 96, 0.4)],
   [T(600, "THEIR BATHROOM,", "w", 96), T(750, "FINISHED,", "y", 120, 0.3), T(900, "AT THE ESTIMATE.", "w", 88, 0.6)],
   OWN_S, CTA_S],
  caption="Answering \"what will it look like\" texts at 10 pm?\n3 clients x 10 minutes a night = 3.5 hours a week, 150+ hours a year from your couch.\nFirst tour free, link in bio."),
 dict(id="d050", date="2026-12-15", angle="pain 2", slug="they_picture_it_wrong", topic="homeowners picture your plan wrong",
  hook_card=[("THEY PICTURE", "dark"), ("YOUR PLAN.", "dark"), ("JUST NOT THE", "dark"), ("WAY YOU DO.", "w")],
  lines=["They picture your plan. Just not the way you do.",
   "You say \"open shelving and a quartz island.\"",
   "You see a bright, finished kitchen.",
   "They see their old kitchen with the cabinets ripped off.",
   "Say you bid ten kitchens a month.",
   "If four can't picture it, that's four decisions on the wrong picture.",
   "Real talk, some people are great at picturing things.",
   "Most homeowners aren't. That's not their job.",
   "When the picture is wrong, any price feels too high.",
   "Show them their own kitchen, finished, so you both see the same thing.", OWN, CTA],
  scenes=[None,
   [T(700, "\"OPEN SHELVING,", "w", 100), T(850, "QUARTZ ISLAND.\"", "y", 100, 0.4)],
   [C(520, "YOU SEE", "g", "dark", 54), T(760, "BRIGHT.", "w", 120, 0.3), T(900, "FINISHED.", "g", 120, 0.5)],
   [C(520, "THEY SEE", "r", "w", 54), T(760, "THEIR OLD KITCHEN,", "w", 88, 0.3), T(900, "RIPPED OPEN.", "r", 110, 0.5)],
   [N(700, "10", "w", 280), T(940, "KITCHEN BIDS A MONTH", "w", 74, 0.3)],
   [N(700, "4", "r", 280), T(940, "DECIDED ON THE WRONG PICTURE", "w", 56, 0.3)],
   REAL("SOME PEOPLE ARE", "GREAT AT PICTURING."),
   [T(700, "MOST AREN'T.", "w", 110), T(850, "NOT THEIR JOB.", "y", 104, 0.4)],
   [T(700, "WRONG PICTURE,", "w", 100), T(850, "EVERY PRICE IS HIGH.", "r", 80, 0.4)],
   [T(600, "THEIR KITCHEN,", "w", 100), T(750, "FINISHED.", "y", 120, 0.3), T(900, "SAME PICTURE.", "w", 96, 0.6)],
   OWN_S, CTA_S],
  caption="They picture your plan. Just not the way you do.\nYou see a finished kitchen. They see theirs ripped open. 4 of 10 bids decided on the wrong picture.\nFirst tour free, link in bio."),
 dict(id="d051", date="2026-12-16", angle="pain 1", slug="idle_crew_two_weeks", topic="crew idle two weeks while estimates wait on a yes",
  hook_card=[("YOUR CREW SAT", "dark"), ("IDLE 2 WEEKS.", "dark"), ("NOT A LEAD", "dark"), ("PROBLEM.", "w")],
  lines=["Your crew sat idle two weeks. That wasn't a lead problem.",
   "Say a crew of three at thirty-five an hour.",
   "Two weeks with no job. That's over eight thousand in labor.",
   "Either you pay them, or you risk losing them.",
   "Meanwhile, you had six estimates out.",
   "Close two more of those, and there's no gap.",
   "Real talk, gaps happen. Weather, permits, slow months.",
   "But a lot of gaps are estimates waiting on a yes.",
   "You already have the leads. They just haven't signed.",
   "Show them their own room, finished, before you leave the estimate.", OWN, CTA],
  scenes=[None,
   [T(560, "CREW OF 3", "grey", 64), N(780, "$35/HR", "w", 220, 0.2)],
   [T(560, "2 WEEKS, NO JOB", "grey", 64), N(780, "$8,400", "r", 210, 0.2), T(1000, "IN LABOR", "w", 80, 0.4)],
   [T(700, "PAY THEM,", "w", 110), T(850, "OR RISK LOSING THEM.", "r", 80, 0.4)],
   [N(700, "6", "y", 280), T(940, "ESTIMATES OUT", "w", 90, 0.3)],
   [T(560, "CLOSE 2 MORE", "grey", 64), N(780, "NO GAP", "g", 220, 0.2)],
   REAL("GAPS HAPPEN.", "WEATHER. PERMITS."),
   [T(700, "MANY GAPS ARE", "w", 100), T(850, "WAITING ON A YES.", "y", 92, 0.4)],
   [T(700, "YOU HAVE THE LEADS.", "w", 82), T(850, "THEY HAVEN'T SIGNED.", "r", 80, 0.4)],
   [T(600, "THEIR OWN ROOM,", "w", 96), T(750, "FINISHED,", "y", 120, 0.3), T(900, "BEFORE YOU LEAVE.", "w", 84, 0.6)],
   OWN_S, CTA_S],
  caption="Your crew sat idle two weeks. That wasn't a lead problem.\nCrew of 3 at $35/hr, 2 weeks = $8,400 in labor. Meanwhile 6 estimates were out. Close 2 more, no gap.\nFirst tour free, link in bio."),
]

def hook_scene(card):
    els = [dict(C(420, "KITCHEN & BATH CONTRACTORS", "dark", "w", 40), at=0)]
    y = 580
    for i, (txt, col) in enumerate(card):
        size = min(104, int(1550 / len(txt)))
        els.append({"type": "text", "at": 0, "y": y, "segs": [[txt, col]], "size": size, "dt": round(-0.3 + 0.3 * i, 2)})
        y += 140
    return {"from": 0, "bg": "yellow", "elements": els}

def main():
    week = {"note": "R360 TikTok week 2026-12-10..12-16", "posts": []}
    for p in POSTS:
        assert len(p["lines"]) == 12 and len(p["scenes"]) == 12, p["id"]
        scenes = [hook_scene(p["hook_card"])]
        for i, els in enumerate(p["scenes"][1:], start=1):
            scenes.append({"from": i, "elements": [dict(e, at=i) for e in els]})
        job = {"episode": p["id"], "series": "KITCHEN & BATH CONTRACTORS", "hook": p["lines"][0], "accent": ACC,
               "voice": f"../voices/{p['id']}.mp3", "atempo": 1.05, "music_vol": 0,
               "out": f"../out/{p['id']}_{p['slug']}.mp4", "lines": p["lines"], "scenes": scenes}
        json.dump(job, open(os.path.join(HERE, "jobs", p["id"] + ".json"), "w"), indent=1)
        words = sum(len(l.split()) for l in p["lines"])
        week["posts"].append({k: p[k] for k in ("id", "date", "angle", "slug", "topic")} |
                             {"time": "23:00", "hook": p["lines"][0], "words": words,
                              "caption": p["caption"] + "\n" + TAGS,
                              "voice_text": ' <break time="0.8s" /> '.join(p["lines"])})
        print(p["id"], words)
    json.dump(week, open(os.path.join(HERE, "week_2026-12-10.json"), "w"), indent=1)

if __name__ == "__main__":
    main()
