#!/usr/bin/env python3
"""R360 TikTok week 2026-12-03..12-09 (d038..d044). Writes jobs/dNNN.json + week_2026-12-03.json."""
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
 dict(id="d038", date="2026-12-03", angle="pain 1", slug="cost_per_job", topic="cost per lead vs cost per job",
  hook_card=[("COST PER LEAD", "dark"), ("WENT UP?", "dark"), ("CHECK COST", "dark"), ("PER JOB.", "w")],
  lines=["Your cost per lead went up. Check your cost per job.",
   "Say you pay a hundred fifty dollars a lead.",
   "Twenty leads a month. Three thousand dollars.",
   "Close three, and each job cost you a thousand.",
   "Close five, and it's six hundred a job.",
   "Same ad bill. Forty percent cheaper per job.",
   "Real talk, lead prices probably won't come down.",
   "But you control what happens after the lead calls.",
   "Most of that is the estimate visit.",
   "Show them their own room, finished, before you leave.", OWN, CTA],
  scenes=[None,
   [T(560, "PER LEAD", "grey", 64), N(780, "$150", "w", 240, 0.2)],
   [T(560, "20 LEADS A MONTH", "grey", 64), N(780, "$3,000", "w", 200, 0.2)],
   [T(560, "CLOSE 3", "grey", 64), N(780, "$1,000", "r", 200, 0.2), T(1000, "PER JOB", "w", 70, 0.4)],
   [T(560, "CLOSE 5", "grey", 64), N(780, "$600", "g", 240, 0.2), T(1000, "PER JOB", "w", 70, 0.4)],
   [T(700, "SAME AD BILL.", "w", 100), T(850, "40% CHEAPER", "g", 110, 0.4), T(990, "PER JOB.", "w", 80, 0.6)],
   REAL("LEAD PRICES PROBABLY", "WON'T COME DOWN."),
   [T(700, "YOU CONTROL", "w", 100), T(850, "WHAT HAPPENS NEXT.", "y", 90, 0.4)],
   [T(700, "MOST OF IT IS", "w", 100), T(850, "THE ESTIMATE VISIT.", "y", 84, 0.4)],
   [T(600, "THEIR OWN ROOM,", "w", 96), T(750, "FINISHED,", "y", 120, 0.3), T(900, "BEFORE YOU LEAVE.", "w", 84, 0.6)],
   OWN_S, CTA_S],
  caption="Your cost per lead went up. Check your cost per job.\n$150 leads, 20 a month = $3k. Close 3 = $1,000 per job. Close 5 = $600. Same ad bill.\nFirst tour free, link in bio."),
 dict(id="d039", date="2026-12-04", angle="pain 2", slug="higher_bid_won", topic="you were cheaper, the higher bid won",
  hook_card=[("YOU WERE", "dark"), ("CHEAPER.", "dark"), ("THEY PICKED", "dark"), ("THE OTHER GUY.", "w")],
  lines=["You were cheaper. They still picked the other guy.",
   "Your kitchen bid, thirty-eight thousand.",
   "His bid, forty-one thousand.",
   "Three thousand more, and he got the job.",
   "Because they could picture what they were paying for.",
   "Most homeowners don't buy the lowest price. They buy the least risk.",
   "Real talk, sometimes the other guy is just better.",
   "But often, the bid that feels safer wins.",
   "And nothing feels safer than seeing it first.",
   "Show them their own kitchen, finished, next to your number.", OWN, CTA],
  scenes=[None,
   [T(560, "YOUR BID", "grey", 64), N(780, "$38,000", "w", 190, 0.2)],
   [T(560, "HIS BID", "grey", 64), N(780, "$41,000", "y", 190, 0.2)],
   [N(700, "+$3,000", "r", 210), T(930, "AND HE GOT THE JOB", "w", 76, 0.4)],
   [T(700, "THEY COULD PICTURE", "w", 88), T(850, "WHAT THEY PAID FOR.", "y", 84, 0.4)],
   [T(700, "NOT THE LOWEST PRICE.", "w", 74), T(850, "THE LEAST RISK.", "g", 100, 0.4)],
   REAL("SOMETIMES HE'S", "JUST BETTER."),
   [T(700, "THE SAFER-FEELING", "w", 90), T(850, "BID WINS.", "y", 120, 0.4)],
   [T(700, "NOTHING FEELS SAFER", "w", 82), T(850, "THAN SEEING IT.", "y", 100, 0.4)],
   [T(600, "THEIR KITCHEN,", "w", 100), T(750, "FINISHED,", "y", 120, 0.3), T(900, "NEXT TO YOUR NUMBER.", "w", 72, 0.6)],
   OWN_S, CTA_S],
  caption="You were cheaper. They still picked the other guy.\n$38k vs $41k, and the $3k-higher bid won. Homeowners don't buy the lowest price, they buy the least risk.\nFirst tour free, link in bio."),
 dict(id="d040", date="2026-12-05", angle="pain 3", slug="yes_in_the_kitchen", topic="yes in the kitchen, no by email",
  hook_card=[("THEY SAID YES", "dark"), ("IN THE KITCHEN.", "dark"), ("THEN NO", "dark"), ("BY EMAIL.", "w")],
  lines=["They said yes in the kitchen. Then no by email.",
   "Standing there, they loved the plan.",
   "\"Sounds great, send it over.\"",
   "Two days later: \"We've decided to wait.\"",
   "Say you get eight of those yeses a month.",
   "Only four sign. Four jobs lost between the kitchen and the inbox.",
   "Real talk, some people just say yes to be polite.",
   "But most lose the picture once you drive away.",
   "All that's left is the price.",
   "Leave them their own kitchen, finished, to look at after you go.", OWN, CTA],
  scenes=[None,
   [T(700, "STANDING THERE,", "w", 100), T(850, "THEY LOVED IT.", "g", 110, 0.4)],
   [T(760, "\"SOUNDS GREAT,", "w", 104), T(900, "SEND IT OVER.\"", "y", 104, 0.3)],
   [C(520, "2 DAYS LATER", "y", "dark", 54), T(760, "\"WE'LL WAIT.\"", "r", 120, 0.3)],
   [N(700, "8", "w", 280), T(940, "YESES A MONTH", "w", 90, 0.3)],
   [N(700, "4", "r", 280), T(940, "ACTUALLY SIGN", "w", 90, 0.3)],
   REAL("SOME SAY YES", "TO BE POLITE."),
   [T(700, "THE PICTURE FADES", "w", 90), T(850, "WHEN YOU DRIVE AWAY.", "y", 74, 0.4)],
   [T(700, "ALL THAT'S LEFT:", "w", 100), T(850, "THE PRICE.", "r", 120, 0.4)],
   [T(600, "LEAVE THEM", "w", 100), T(750, "THEIR KITCHEN,", "y", 110, 0.3), T(900, "FINISHED.", "y", 120, 0.5)],
   OWN_S, CTA_S],
  caption="They said yes in the kitchen. Then no by email.\n8 kitchen-table yeses a month, 4 sign. The picture fades when you drive away, the price doesn't.\nFirst tour free, link in bio."),
 dict(id="d041", date="2026-12-06", angle="pain 4", slug="price_the_free_estimate", topic="put a price on the free estimate",
  hook_card=[("THE FREE", "dark"), ("ESTIMATE", "dark"), ("ISN'T FREE.", "dark"), ("PRICE IT.", "w")],
  lines=["The free estimate isn't free. Put a price on it.",
   "One hour driving there and back.",
   "Two hours walking the job with them.",
   "Three hours writing it up.",
   "Six hours. At seventy-five an hour, that's four hundred fifty dollars.",
   "Ten a month, and seven don't sign. Over three thousand, gone.",
   "Real talk, you can't stop giving estimates.",
   "But you can make each one more likely to land.",
   "They decide at the visit, not when they read the PDF.",
   "Show them their own room, finished, during that visit.", OWN, CTA],
  scenes=[None,
   [C(520, "DRIVING", "y", "dark", 54), N(760, "1 HR", "w", 220, 0.3)],
   [C(520, "WALKING THE JOB", "y", "dark", 54), N(760, "2 HRS", "w", 220, 0.3)],
   [C(520, "WRITING IT UP", "y", "dark", 54), N(760, "3 HRS", "w", 220, 0.3)],
   [T(560, "6 HRS × $75", "grey", 64), N(780, "$450", "r", 240, 0.2), T(1000, "PER ESTIMATE", "w", 70, 0.4)],
   [T(560, "10 A MONTH, 7 DON'T SIGN", "grey", 56), N(780, "$3,150", "r", 210, 0.2)],
   REAL("YOU CAN'T STOP", "GIVING ESTIMATES."),
   [T(700, "MAKE EACH ONE", "w", 100), T(850, "MORE LIKELY TO LAND.", "y", 74, 0.4)],
   [T(700, "THEY DECIDE AT", "w", 100), T(850, "THE VISIT.", "y", 120, 0.4)],
   [T(600, "THEIR OWN ROOM,", "w", 96), T(750, "FINISHED,", "y", 120, 0.3), T(900, "DURING THE VISIT.", "w", 84, 0.6)],
   OWN_S, CTA_S],
  caption="The free estimate isn't free. Put a price on it.\n1 hr driving + 2 hrs on site + 3 hrs writing = 6 hrs, about $450 at $75/hr. 10 a month, 7 don't sign = $3,150 gone.\nFirst tour free, link in bio."),
 dict(id="d042", date="2026-12-07", angle="pain 5", slug="rewrote_three_times", topic="rewriting the same estimate three times",
  hook_card=[("THEY CHANGED", "dark"), ("THEIR MIND 3X.", "dark"), ("YOU REWROTE", "dark"), ("IT 3X.", "w")],
  lines=["They changed their mind three times. You rewrote it three times.",
   "First, the tub stays.",
   "Then the tub goes, and it's a walk-in shower.",
   "Then, \"what if we move the vanity?\"",
   "Two hours a rewrite. Six hours on one bid.",
   "Do that on four jobs a month. Twenty-four hours.",
   "Real talk, changes are part of remodeling.",
   "But most of these happen because they can't see the first version.",
   "They're designing in their heads, through you.",
   "Show them their own bathroom, finished, and decide once.", OWN, CTA],
  scenes=[None,
   [C(520, "VERSION 1", "y", "dark", 54), T(760, "THE TUB STAYS.", "w", 110, 0.3)],
   [C(520, "VERSION 2", "y", "dark", 54), T(760, "WALK-IN SHOWER.", "w", 104, 0.3)],
   [C(520, "VERSION 3", "y", "dark", 54), T(760, "\"MOVE THE VANITY?\"", "r", 92, 0.3)],
   [T(560, "2 HRS A REWRITE", "grey", 64), N(780, "6 HRS", "r", 220, 0.2), T(1000, "ON ONE BID", "w", 70, 0.4)],
   [T(560, "4 JOBS A MONTH", "grey", 64), N(780, "24 HRS", "r", 220, 0.2)],
   REAL("CHANGES ARE PART", "OF REMODELING."),
   [T(700, "THEY CAN'T SEE", "w", 100), T(850, "THE FIRST VERSION.", "y", 88, 0.4)],
   [T(700, "DESIGNING IN", "w", 100), T(850, "THEIR HEADS.", "r", 110, 0.4)],
   [T(600, "THEIR BATHROOM,", "w", 96), T(750, "FINISHED.", "y", 120, 0.3), T(900, "DECIDE ONCE.", "w", 96, 0.6)],
   OWN_S, CTA_S],
  caption="They changed their mind three times. You rewrote it three times.\n2 hours a rewrite = 6 hours on one bid. 4 jobs a month = 24 hours.\nFirst tour free, link in bio."),
 dict(id="d043", date="2026-12-08", angle="pain 2", slug="materials_on_paper", topic="better materials are invisible on paper",
  hook_card=[("BETTER", "dark"), ("MATERIALS ARE", "dark"), ("INVISIBLE", "dark"), ("ON PAPER.", "w")],
  lines=["Better materials are invisible on paper.",
   "You quote plywood cabinets and soft-close drawers.",
   "The other bid quotes particle board.",
   "Yours is five thousand dollars more.",
   "On paper, both just say \"kitchen cabinets.\"",
   "So your five thousand looks like profit, not quality.",
   "Real talk, some clients only care about price.",
   "But most would pay for quality they can actually see.",
   "A spec sheet doesn't show them that.",
   "Show them their own kitchen, finished, and what the difference looks like.", OWN, CTA],
  scenes=[None,
   [T(650, "PLYWOOD CABINETS.", "w", 88), T(790, "SOFT-CLOSE", "y", 100, 0.3), T(930, "DRAWERS.", "y", 100, 0.5)],
   [T(700, "THE OTHER BID:", "w", 100), T(850, "PARTICLE BOARD.", "r", 100, 0.4)],
   [T(560, "YOURS IS", "grey", 64), N(780, "+$5,000", "r", 200, 0.2)],
   [T(560, "ON PAPER, BOTH SAY", "grey", 60), T(780, "\"KITCHEN", "w", 120, 0.2), T(930, "CABINETS.\"", "w", 120, 0.4)],
   [T(700, "$5K LOOKS LIKE", "w", 100), T(850, "PROFIT.", "r", 120, 0.3), T(1000, "NOT QUALITY.", "y", 96, 0.5)],
   REAL("SOME CLIENTS ONLY", "CARE ABOUT PRICE."),
   [T(700, "MOST PAY FOR", "w", 100), T(850, "WHAT THEY CAN SEE.", "y", 88, 0.4)],
   [T(700, "A SPEC SHEET", "w", 100), T(850, "WON'T SHOW IT.", "r", 110, 0.4)],
   [T(600, "THEIR KITCHEN,", "w", 100), T(750, "FINISHED.", "y", 120, 0.3), T(900, "SEE THE DIFFERENCE.", "w", 78, 0.6)],
   OWN_S, CTA_S],
  caption="Better materials are invisible on paper.\nPlywood + soft-close vs particle board, $5k more. On paper both say \"kitchen cabinets,\" so your $5k looks like profit.\nFirst tour free, link in bio."),
 dict(id="d044", date="2026-12-09", angle="pain 1", slug="leads_vs_closing_budget", topic="marketing budget for leads, nothing for closing",
  hook_card=[("THOUSANDS", "dark"), ("ON LEADS.", "dark"), ("ZERO ON", "dark"), ("CLOSING THEM.", "w")],
  lines=["Thousands on leads. Zero on closing them.",
   "Say ads, website and lead services cost two thousand a month.",
   "Twenty-four thousand a year to make the phone ring.",
   "Now, what do you spend on the estimate visit?",
   "For most remodelers, it's a tape measure and a PDF.",
   "That visit is where the twenty-four thousand pays off, or doesn't.",
   "Real talk, you need leads. No argument.",
   "But a better close makes every dollar work harder.",
   "Two more yeses out of ten, from the same spend.",
   "Show them their own room, finished, at the visit.", OWN, CTA],
  scenes=[None,
   [T(560, "ADS + WEBSITE + LEADS", "grey", 60), N(780, "$2,000", "w", 200, 0.2), T(1000, "A MONTH", "w", 70, 0.4)],
   [N(700, "$24K", "r", 240), T(940, "A YEAR FOR THE PHONE", "w", 76, 0.4)],
   [T(700, "ON THE ESTIMATE", "w", 100), T(850, "VISIT?", "y", 130, 0.4)],
   [T(700, "A TAPE MEASURE", "w", 100), T(850, "AND A PDF.", "r", 110, 0.4)],
   [T(700, "WHERE THE $24K", "w", 100), T(850, "PAYS OFF. OR DOESN'T.", "y", 72, 0.4)],
   REAL("YOU NEED LEADS.", "NO ARGUMENT."),
   [T(700, "A BETTER CLOSE", "w", 100), T(850, "WORKS EVERY DOLLAR.", "g", 80, 0.4)],
   [N(700, "+2 / 10", "g", 200), T(940, "SAME SPEND", "w", 90, 0.4)],
   [T(600, "THEIR OWN ROOM,", "w", 96), T(750, "FINISHED,", "y", 120, 0.3), T(900, "AT THE VISIT.", "w", 90, 0.6)],
   OWN_S, CTA_S],
  caption="Thousands on leads. Zero on closing them.\n$2k a month on ads, site and lead services = $24k a year. The estimate visit is still a tape measure and a PDF.\nFirst tour free, link in bio."),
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
    week = {"note": "R360 TikTok week 2026-12-03..12-09", "posts": []}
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
    json.dump(week, open(os.path.join(HERE, "week_2026-12-03.json"), "w"), indent=1)

if __name__ == "__main__":
    main()
