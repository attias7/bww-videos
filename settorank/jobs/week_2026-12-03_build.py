import json
W=json.load(open('week_2026-12-03.json'))
def T(at,y,segs,size=90,dt=0):
    if isinstance(segs,str): segs=[[segs,'w']]
    return {"type":"text","at":at,"y":y,"segs":segs,"size":size,"dt":dt}
def chip(at,y,text,fill='y',color='dark',size=56,dt=0): return {"type":"chip","at":at,"y":y,"text":text,"fill":fill,"color":color,"size":size,"dt":dt}
def ck(at,y,items): return {"type":"checklist","at":at,"y":y,"items":[{"text":t,"ok":ok,"at":a,"dt":d} for t,ok,a,d in items]}
def flow(at,y,nodes,gap=200): return {"type":"flow","at":at,"y":y,"gap":gap,"nodes":[{"label":l,"color":c,"at":a,"dt":d} for l,c,a,d in nodes]}
def hook(segs): # list of (text,color,size)
    ys=[560,720,890]; return {"from":0,"bg":"yellow","elements":[T(0,ys[i],[[t,c]],s,[-0.3,0,0.4][i]) for i,(t,c,s) in enumerate(segs)]}
def real(i): return {"from":i,"elements":[T(i,500,[["REAL TALK","y"]],80),T(i,700,"IT BUILDS THE SITE.",84,0.4),T(i,900,[["IT DOESN'T","grey"]],72,1.6),T(i,1020,[["GUARANTEE RANKINGS.","grey"]],72,1.8)]}
def cta(i): return {"from":i,"elements":[T(i,700,"BUILD ONE",110),T(i,850,[["FREE.","y"]],130,0.2),chip(i,1150,"Link in bio · settorank.com",size=50,dt=0.6)]}
S={}
S[31]=[hook([("SAME NAME.","dark",120),("SAME NUMBER.","dark",116),("EVERYWHERE.","w",116)]),
 {"from":1,"elements":[chip(1,560,"Site: (555) 010-1111",fill='w',size=56),chip(2,720,"Google profile: (555) 010-2222",fill='w',size=52),chip(3,880,"Old listing: (555) 010-3333",fill='w',size=52)]},
 {"from":4,"elements":[T(4,620,"WHICH ONE",110),T(4,770,[["DO THEY CALL?","r"]],100,0.5),T(5,1000,[["LOOKS LIKE 3 BUSINESSES.","grey"]],64)]},
 {"from":6,"elements":[T(6,520,"PICK ONE NAME.",96),T(6,660,[["PICK ONE NUMBER.","y"]],96,0.6),ck(7,860,[("The site",True,7,0),("The profile",True,7,0.6),("Every listing",True,7,1.2)])]},
 {"from":8,"elements":[flow(8,520,[("Same name + number","y",8,0),("Every page","w",8,1.0)]),T(9,1000,"NEW RENTER?",84),T(9,1120,[["UPDATE IT ONCE.","g"]],90,0.5)]},
 real(10),cta(11)]
S[32]=[hook([("A SLOW SITE","dark",116),("LOSES","dark",130),("THE CALL.","w",124)]),
 {"from":1,"elements":[{"type":"browser","at":1,"y":420,"url":"preview.settorank.com","title":"Loading...","button":"Call now"},T(2,1380,[["STILL LOADING...","r"]],76)]},
 {"from":3,"elements":[T(3,640,"BACK BUTTON.",110),T(3,800,[["NEXT RESULT GETS THE CALL.","r"]],62,0.6)]},
 {"from":4,"elements":[T(4,560,"THE USUAL REASON?",84),T(4,700,[["HUGE PHOTOS.","y"]],116,0.5),T(5,940,[["STRAIGHT OFF A PHONE","grey"]],70),T(5,1050,[["= WAY TOO BIG","grey"]],70,0.5)]},
 {"from":6,"elements":[ck(6,520,[("Shrink images first",True,6,0),("Then upload",True,6,0.8),("Test on mobile data",True,7,0),("Not office wifi",True,7,0.8)])]},
 {"from":8,"elements":[flow(8,520,[("Your WordPress","y",8,0),("Your images","w",8,1.0),("Your hosting","g",8,2.0)]),T(9,1250,[["TEST. FIX. TEST AGAIN.","y"]],70)]},
 real(10),cta(11)]
S[33]=[hook([("OPEN ON","dark",124),("SUNDAY? SAY IT","dark",100),("ON THE PAGE.","w",112)]),
 {"from":1,"elements":[T(1,600,"SUNDAY NIGHT.",100),T(1,750,[["THE HEATER JUST DIED.","r"]],76,0.6)]},
 {"from":2,"elements":[T(2,560,"THEY LAND ON YOUR SITE.",72),T(3,740,[["NO HOURS.","grey"]],100),T(3,880,[["DOES ANYONE PICK UP?","grey"]],72,0.6),T(4,1100,[["KEEP SCROLLING.","r"]],84)]},
 {"from":5,"elements":[T(5,480,[["WEEKEND OR LATE CALLS?","y"]],70),T(5,600,"SAY IT IN PLAIN WORDS.",72,0.6),chip(6,820,"Near the call button",fill='w',size=56),chip(6,960,"In the page's answers",fill='w',size=56,dt=0.7),T(7,1180,[["ONLY IF IT'S TRUE.","g"]],84)]},
 {"from":8,"elements":[flow(8,520,[("Questions + answers","y",8,0),("Every page","w",8,1.0),("Edit in WordPress","g",9,0)])]},
 real(10),cta(11)]
S[34]=[hook([("BEFORE YOU RENT","dark",100),("THE SITE, CALL","dark",104),("THE BUSINESS.","w",110)]),
 {"from":1,"elements":[T(1,560,"CALL LIKE",100),T(1,700,[["A CUSTOMER WOULD.","y"]],86,0.4),ck(2,900,[("Do they pick up?",False,2,0),("Do they call back?",False,2,0.9)])]},
 {"from":3,"elements":[flow(3,520,[("Every lead","y",3,0),("Their phone","w",3,1.0)]),T(4,1000,"MISSED CALLS",96),T(4,1140,[["= DEAD LEADS.","r"]],96,0.5)]},
 {"from":5,"elements":[T(5,640,[["\"THE SITE","grey"]],100),T(5,780,[["DOESN'T WORK.\"","grey"]],100,0.4)]},
 {"from":6,"elements":[T(6,560,"PICK THE ONE",96),T(6,700,[["WHO ANSWERS.","g"]],104,0.4),T(7,940,"EVEN IF ANOTHER",76),T(7,1050,"OFFERS A LITTLE MORE.",70,0.4)]},
 {"from":8,"elements":[flow(8,520,[("Quote requests","w",8,0),("The renter you pick","y",8,1.0),("Swap later, no rebuild","g",9,0)])]},
 real(10),cta(11)]
S[35]=[hook([("BUILD THE","dark",124),("WINTER PAGE","dark",116),("IN THE SUMMER.","w",104)]),
 {"from":1,"elements":[chip(1,600,"Furnace repair: searched when it's cold",fill='w',size=48),chip(2,760,"AC repair: searched when it's hot",fill='w',size=48)]},
 {"from":3,"elements":[T(3,600,"NEW PAGES CAN TAKE",76),T(3,720,[["MONTHS TO RANK.","y"]],96,0.4),T(4,960,"BUILD IT WHEN IT'S COLD?",68),T(4,1070,[["YOU'RE LATE.","r"]],100,0.6)]},
 {"from":5,"elements":[T(5,460,[["BUILD A SEASON EARLY","y"]],72),ck(6,600,[("Snow removal",True,6,0),("Heating",True,6,0.4),("Gutters",True,6,0.8),("Pools",True,6,1.2)])]},
 {"from":7,"elements":[T(7,640,"LET THEM GET FOUND",80),T(7,770,[["BEFORE THE RUSH.","g"]],96,0.5)]},
 {"from":8,"elements":[flow(8,520,[("Every service","y",8,0),("Seasonal ones too","w",8,1.0),("Add more in WordPress","g",9,0)])]},
 real(10),cta(11)]
S[36]=[hook([("WHAT HAPPENS","dark",112),("AFTER THEY HIT","dark",104),("SUBMIT?","w",140)]),
 {"from":1,"elements":[T(1,600,"ON MOST SITES?",90),T(1,750,[["NOTHING.","r"]],130,0.4),T(2,960,[["DID IT SEND?","grey"]],80),T(2,1070,[["IS ANYONE COMING?","grey"]],80,0.6)]},
 {"from":3,"elements":[T(3,600,"2 MORE FORMS",104),T(3,750,"ON OTHER SITES.",84,0.4),T(4,980,[["NOW IT'S A RACE.","r"]],90)]},
 {"from":5,"elements":[T(5,480,[["SHOW A CLEAR MESSAGE","y"]],72),chip(6,700,"We got it.",fill='w',size=64),chip(6,860,"You'll hear back today.",fill='w',size=58,dt=0.7),T(7,1080,"THEN MAKE SURE",76),T(7,1190,[["THE RENTER DOES.","g"]],84,0.4)]},
 {"from":8,"elements":[flow(8,520,[("Quote request","w",8,0),("Straight to email","y",8,1.0)]),T(9,1000,[["SPEED: THE RENTER'S JOB.","w"]],62),T(9,1110,[["DELIVERY: YOURS.","g"]],76,0.6)]},
 real(10),cta(11)]
S[37]=[hook([("YOUR SITE","dark",124),("ISN'T DONE ON","dark",104),("LAUNCH DAY.","w",116)]),
 {"from":1,"elements":[flow(1,520,[("Build","w",1,0),("Publish","w",1,0.6),("Walk away","r",1,1.2)],gap=180),T(2,1150,[["THEN: \"WHY IS IT STUCK?\"","grey"]],66)]},
 {"from":3,"elements":[T(3,640,"ONCE A MONTH,",100),T(3,790,[["OPEN IT UP.","y"]],110,0.5)]},
 {"from":4,"elements":[ck(4,480,[("Answer what callers ask",True,4,0),("New service = new page",True,5,0),("New town = new page",True,6,0)])]},
 {"from":7,"elements":[T(7,640,"SMALL UPDATES.",104),T(7,790,[["EVERY MONTH.","g"]],110,0.5)]},
 {"from":8,"elements":[flow(8,520,[("First version: fast","y",8,0),("Your WordPress","w",8,1.0)]),T(9,1050,"THE MONTHLY PART",84),T(9,1170,[["IS YOURS.","g"]],100,0.4)]},
 real(10),cta(11)]
for k,v in W.items():
    k=int(k)
    job={"episode":k,"series":"RANK & RENT · BUILD FASTER","hook":v['lines'][0],"accent":[64,200,255],
         "voice":f"../voices/ep{k}.mp3","atempo":1.08,"music_vol":0,"out":f"../out/ep{k}_{v['slug']}.mp4",
         "lines":v['lines'],"scenes":S[k]}
    json.dump(job,open(f'ep{k}.json','w'),indent=1)
print('ok')
