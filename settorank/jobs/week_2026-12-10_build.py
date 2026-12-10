import json
W=json.load(open('week_2026-12-10.json'))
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
S[38]=[hook([("A KEYWORD","dark",124),("DOMAIN ISN'T","dark",110),("A SHORTCUT.","w",116)]),
 {"from":1,"elements":[chip(1,560,"cityservicepros.com - taken",fill='w',size=50),chip(1,700,"bestcityservice.com - taken",fill='w',size=50,dt=0.7),T(2,940,[["HOURS OF CHECKING NAMES.","grey"]],64)]},
 {"from":3,"elements":[T(3,600,"THEN THE SITE GOES UP",72),T(3,720,[["WITH 3 THIN PAGES.","r"]],90,0.5)]},
 {"from":4,"elements":[T(4,560,[["THE DOMAIN","grey"]],96),T(4,690,[["WAS NEVER THE HARD PART.","grey"]],66,0.4),T(5,900,"THE PAGES ARE.",104),T(5,1050,[["AND THE TIME.","y"]],96,0.6)]},
 {"from":6,"elements":[T(6,560,"PICK A CLEAN NAME",88),T(6,690,[["YOU CAN SAY ON THE PHONE.","y"]],64,0.5),T(7,950,"THEN SPEND YOUR TIME",76),T(7,1060,[["ON THE PAGES.","g"]],100,0.4)]},
 {"from":8,"elements":[flow(8,520,[("Every service page","y",8,0),("Every nearby town","w",8,1.0),("Your domain, your WordPress","g",9,0)])]},
 real(10),cta(11)]
S[39]=[hook([("WRITE FOR","dark",124),("THE CALLER,","dark",116),("NOT FOR GOOGLE.","w",100)]),
 {"from":1,"elements":[T(1,600,"WHO LANDS ON IT?",96),T(2,800,[["WATER ON THE FLOOR.","b"]],80),T(2,920,[["PHONE IN ONE HAND.","b"]],80,0.6)]},
 {"from":3,"elements":[T(3,600,[["A HISTORY OF PLUMBING?","grey"]],70),T(3,740,[["NO.","r"]],140,0.4),T(4,1000,[["THEY WANT 3 ANSWERS.","y"]],80)]},
 {"from":5,"elements":[ck(5,520,[("Do you fix this?",True,5,0),("Do you come here?",True,5,1.0),("How do I reach you?",True,5,2.0)])]},
 {"from":6,"elements":[T(6,600,"NEAR THE TOP.",104),T(6,750,[["PLAIN WORDS.","y"]],110,0.5),T(7,1000,[["DETAILS BELOW, FOR SCROLLERS.","grey"]],58)]},
 {"from":8,"elements":[{"type":"browser","at":8,"y":420,"url":"preview.settorank.com","title":"Water Heater Repair","button":"Call now"},T(9,1380,[["EDIT ANY LINE IN WORDPRESS.","g"]],58)]},
 real(10),cta(11)]
S[40]=[hook([("SMALL JOBS","dark",124),("CAN'T PAY","dark",124),("THE RENT.","w",124)]),
 {"from":1,"elements":[T(1,600,"PICKING A NICHE?",92),T(1,740,[["LOOK AT THE JOB SIZE.","y"]],76,0.5)]},
 {"from":2,"elements":[chip(2,560,"Quick, cheap fix",fill='w',size=60),T(3,800,"THE OWNER CAN'T PAY",80),T(3,920,[["MUCH FOR A LEAD.","r"]],90,0.4)]},
 {"from":4,"elements":[T(4,460,[["BIGGER JOBS:","g"]],96),ck(5,600,[("Roofs",True,5,0),("Remodels",True,5,0.4),("Foundations",True,5,0.8),("New heating systems",True,5,1.2)])]},
 {"from":6,"elements":[T(6,600,"ONE JOB",110),T(6,750,"COVERS A LOT OF RENT.",76,0.4),T(7,980,[["SO THEY WANT THE CALLS.","g"]],76)]},
 {"from":8,"elements":[flow(8,520,[("Your niche","y",8,0),("Your city + services","w",8,1.0),("See it before you pay","g",9,0)])]},
 real(10),cta(11)]
S[41]=[hook([("WHO IS BEHIND","dark",104),("THIS SITE?","dark",120),("SAY IT.","w",140)]),
 {"from":1,"elements":[T(1,560,"HOMEOWNERS CHECK",84),T(1,680,[["BEFORE THEY CALL.","y"]],84,0.4),ck(2,880,[("Names",False,2,0),("About page",False,2,0.5),("Service area",False,2,1.0)])]},
 {"from":3,"elements":[T(3,640,[["FEELS LIKE","grey"]],100),T(3,780,[["NOBODY IS THERE.","r"]],96,0.4)]},
 {"from":4,"elements":[T(4,560,"SAY WHO ANSWERS",88),T(4,680,[["THE PHONE.","y"]],110,0.4),T(5,940,"RENTED? NAME THE BUSINESS",64),T(5,1040,[["THAT DOES THE WORK.","g"]],72,0.5)]},
 {"from":6,"elements":[chip(6,560,"Fake licenses",fill='r',color='w',size=60),chip(6,720,"Fake years in business",fill='r',color='w',size=56,dt=0.7),T(7,960,[["ONLY WHAT'S TRUE.","g"]],96)]},
 {"from":8,"elements":[{"type":"shield","at":8,"y":520},T(8,1000,"NO INVENTED LICENSES",72),T(8,1110,"OR AWARDS.",72,0.4),T(9,1280,[["REAL DETAILS: YOU ADD THEM.","g"]],58)]},
 real(10),cta(11)]
S[42]=[hook([("DON'T BUILD","dark",120),("10 SITES.","dark",130),("BUILD ONE.","w",130)]),
 {"from":1,"elements":[T(1,560,[["10 NICHES. 10 CITIES.","grey"]],76),T(1,680,[["ALL AT ONCE.","grey"]],80,0.6),T(2,900,"10 SITES.",110),T(2,1050,[["NO TIME FOR ANY.","r"]],90,0.5)]},
 {"from":3,"elements":[ck(3,560,[("Updates",False,3,0),("Calls to business owners",False,3,0.7)])]},
 {"from":4,"elements":[T(4,560,"BUILD ONE.",110),T(4,700,[["WATCH WHAT HAPPENS.","y"]],80,0.5),chip(5,920,"Which pages get seen?",fill='w',size=56),chip(5,1060,"What do callers ask?",fill='w',size=56,dt=0.8)]},
 {"from":6,"elements":[flow(6,520,[("Fix what you learn","y",6,0),("Site two, better","g",7,0)])]},
 {"from":8,"elements":[flow(8,520,[("Niche + city","w",8,0),("Full site","y",8,1.0)]),T(9,1000,"READY FOR SITE TWO?",76),T(9,1120,[["IT'S QUICK.","g"]],100,0.4)]},
 real(10),cta(11)]
S[43]=[hook([("IS GOOGLE","dark",124),("EVEN SEEING","dark",116),("YOUR SITE?","w",120)]),
 {"from":1,"elements":[flow(1,520,[("Built","w",1,0),("Published","w",1,0.6)],gap=180),T(2,1000,"WEEKS LATER:",84),T(2,1120,[["0 VISITS.","r"]],120,0.5)]},
 {"from":3,"elements":[T(3,600,"SOMETIMES THE PAGES",80),T(3,720,[["WERE NEVER PICKED UP.","r"]],76,0.5)]},
 {"from":4,"elements":[T(4,480,[["GOOGLE SEARCH CONSOLE","y"]],70),T(4,590,"FREE.",90,0.5),{"type":"steps","at":5,"y":760,"items":[{"text":"Add your site","at":5,"dt":0},{"text":"Submit your sitemap","at":5,"dt":0.8},{"text":"Check indexed pages","at":6,"dt":0}]}]},
 {"from":7,"elements":[T(7,600,"A PAGE LEFT OUT?",96),T(7,750,[["FIND OUT WHY.","y"]],104,0.5)]},
 {"from":8,"elements":[flow(8,520,[("Your WordPress","y",8,0),("Your Search Console","w",8,1.0)]),T(9,1000,[["YOUR SITE. YOUR DATA.","g"]],80)]},
 real(10),cta(11)]
S[44]=[hook([("ASK EVERY","dark",124),("CUSTOMER","dark",124),("FOR A REVIEW.","w",108)]),
 {"from":1,"elements":[ck(1,520,[("Job done",True,1,0),("Happy customer",True,1,0.7),("Asked for a review",False,2,0)])]},
 {"from":3,"elements":[T(3,600,"THE EASIEST TRUST",88),T(3,720,"YOU'LL EVER GET.",88,0.4),T(3,900,[["GONE.","r"]],130,1.4)]},
 {"from":4,"elements":[T(4,500,[["TELL THE RENTER:","y"]],80),T(4,620,"ASK RIGHT AFTER THE JOB.",70,0.5),chip(5,860,"Short text + direct link",fill='w',size=58)]},
 {"from":6,"elements":[T(6,600,"REAL REVIEWS.",104),T(6,750,[["REAL CUSTOMERS.","g"]],100,0.5),T(7,980,[["NEVER WRITE THEM YOURSELF.","r"]],62)]},
 {"from":8,"elements":[{"type":"shield","at":8,"y":520},T(8,1000,"NO MADE-UP REVIEWS.",76),T(9,1130,[["THE REAL ONES: YOURS.","g"]],76)]},
 real(10),cta(11)]
for k,v in W.items():
    k=int(k)
    job={"episode":k,"series":"RANK & RENT · BUILD FASTER","hook":v['lines'][0],"accent":[64,200,255],
         "voice":f"../voices/ep{k}.mp3","atempo":1.08,"music_vol":0,"out":f"../out/ep{k}_{v['slug']}.mp4",
         "lines":v['lines'],"scenes":S[k]}
    json.dump(job,open(f'ep{k}.json','w'),indent=1)
print('ok')
