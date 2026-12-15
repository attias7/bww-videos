import json
def T(at,y,segs,size=90,dt=0):
    if isinstance(segs,str): segs=[[segs,'w']]
    return {"type":"text","at":at,"y":y,"segs":segs,"size":size,"dt":dt}
def chip(at,y,text,fill='y',color='dark',size=56,dt=0): return {"type":"chip","at":at,"y":y,"text":text,"fill":fill,"color":color,"size":size,"dt":dt}
L=["Plumbers will pay you every month for this.",            #0 S1 hook
   "Not a course. Not an app.",                               #1 Q1
   "Two a.m. A pipe bursts in some small town.",              #2 S1
   "The homeowner googles emergency plumber.",                #3 S1
   "So who gets the call?",                                   #4 Q1
   "You'd think the biggest plumber in town.",                #5 H1-A
   "Nope. Whoever shows up first on Google.",                 #6 H1-B
   "Sometimes that's a small site, built by someone who isn't a plumber.", #7
   "The calls go to a real local plumber,",                   #8
   "who pays the site owner every month.",                    #9
   "It's called rank and rent.",                              #10 reveal / R1
   "But here's the part nobody posts.",                       #11 R1
   "I've built fifty of these sites.",                        #12 S2
   "I thought building them was the hard part.",              #13 H2-A
   "Wrong. Google takes months to trust a new site.",         #14 H2-B
   "Then Google's spam update hit some of my pages.",         #15 S2
   "So why keep going?",                                      #16 Q2
   "Because one of them, in Reno, sends a contractor five to seven leads a month.", #17
   "Next: a wheel picks a random town, and I build one live."] #18 R2
S=[
 {"from":0,"elements":[T(0,330,"PLUMBERS WILL PAY YOU",78,-0.3),T(0,450,[["EVERY MONTH","y"]],120,-0.1),T(0,575,"FOR THIS.",96,0.15),
   {"type":"ringing","at":0,"y":800,"name":"Homeowner","sub":"from your website"}]},
 {"from":1,"elements":[{"type":"checklist","at":1,"y":560,"items":[{"text":"A course","ok":False,"at":1,"dt":0},{"text":"An app","ok":False,"at":1,"dt":0.7}]}]},
 {"from":2,"elements":[{"type":"bignum","at":2,"y":620,"text":"2:00 AM","size":200,"color":"w"},T(2,860,[["PIPE BURST.","b"]],110,0.8),T(2,1010,[["SMALL TOWN.","grey"]],80,1.2)]},
 {"from":3,"elements":[{"type":"google_phone","at":3,"y":380,"query":"emergency plumber near me"}]},
 {"from":4,"elements":[T(4,640,"SO WHO GETS",104),T(4,800,[["THE CALL?","y"]],140,0.3)]},
 {"from":5,"elements":[chip(5,600,"The biggest plumber in town?",fill='w',size=56),T(5,820,[["(that's what I thought)","grey"]],56,0.6)]},
 {"from":6,"elements":[{"type":"results","at":6,"y":330,"query":"emergency plumber near me","mine":0,"label":"#1",
    "items":[["smalltown-emergencyplumber.com","24/7 Emergency Plumber","Smalltown · Call now"],["angi.com","Top 10 Plumbers Near You","Directory"],["yelp.com","Best Plumbers in Smalltown","Directory"],["facebook.com","Joe's Plumbing","Facebook page"]]}]},
 {"from":7,"elements":[{"type":"browser","at":7,"y":360,"url":"smalltown-emergencyplumber.com","title":"Emergency Plumber","button":"Call now"},
    T(7,1350,[["BUILT BY SOMEONE","w"]],70,0.8),T(7,1450,[["WHO ISN'T A PLUMBER.","y"]],70,1.2)]},
 {"from":8,"elements":[{"type":"flow","at":8,"y":420,"gap":260,"nodes":[{"label":"The website","color":"w","at":8,"dt":0},{"label":"Real local plumber","color":"b","at":8,"dt":0.8},{"label":"Pays the site owner monthly","color":"g","at":9,"dt":0}]}]},
 {"from":10,"bg":"yellow","elements":[T(10,640,[["IT'S CALLED","dark"]],100,-0.2),T(10,800,[["RANK & RENT.","w"]],140,0.2)]},
 {"from":11,"elements":[T(11,640,"THE PART",110),T(11,800,[["NOBODY POSTS.","r"]],120,0.3)]},
 {"from":12,"elements":[{"type":"bignum","at":12,"y":680,"text":"50","size":360,"color":"y"},T(12,950,"SITES BUILT.",96,0.4)]},
 {"from":13,"elements":[T(13,600,"THE HARD PART:",88),T(13,740,[["BUILDING IT?","grey"]],110,0.4)]},
 {"from":14,"elements":[T(14,470,[["WRONG.","r"]],150),T(14,640,"GOOGLE TAKES",84,0.6),T(14,750,[["MONTHS.","y"]],120,0.9),{"type":"calendar","at":14,"y":1060,"labels":["M1","M2","M3"],"dt":1.2}]},
 {"from":15,"elements":[chip(15,560,"GOOGLE SPAM UPDATE",fill='r',color='w',size=60),T(15,780,"SOME OF MY PAGES:",80,0.5),T(15,930,[["GONE.","r"]],150,1.0)]},
 {"from":16,"elements":[T(16,640,"SO WHY",120),T(16,800,[["KEEP GOING?","y"]],130,0.2)]},
 {"from":17,"elements":[{"type":"cards","at":17,"y":520,"items":[{"head":"ONE SITE · RENO","big":"5–7","sub":"leads a month to a contractor","color":"g","at":17,"dt":0.4}]}]},
 {"from":18,"elements":[T(18,480,[["NEXT:","y"]],100),T(18,640,"A WHEEL PICKS",96,0.3),T(18,770,"A RANDOM TOWN.",96,0.6),T(18,960,[["I BUILD IT LIVE.","g"]],100,1.6),chip(18,1200,"Follow so you see if it gets a call",fill='w',size=46,dt=2.4)]},
]
job={"episode":"viral01","series":"REAL SITES · BUILT IN PUBLIC","hook":L[0],"accent":[64,200,255],
     "voice":"../voices/viral01.mp3","atempo":1.08,"out":"../out/viral01_plumbers_pay_rent.mp4","lines":L,"scenes":S}
json.dump(job,open('viral01.json','w'),indent=1)
print(len(L), sum(len(l.split()) for l in L),'words')
