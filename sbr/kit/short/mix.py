import numpy as np,json,wave,subprocess,sys
SR=44100
def rd(f):
    w=wave.open(f);x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels()).mean(1)/32768;return x
def hz(m):return 440*2**((m-69)/12)
def mk(n):
    v=rd(f'v/{n}.wav');D=len(v)/SR+(.45 if n!=1 else .08);N=int(int(D*30)/30*SR);rng=np.random.default_rng(n)
    V=np.zeros(N);V[:min(N,len(v))]=v[:N]
    def add(b,s,t):
        i=int(t*SR)
        if i<N and i>=0: j=min(N,i+len(s));b[i:j]+=s[:j-i]
    T=lambda d:np.arange(int(d*SR))/SR
    m=np.zeros(N);bt=60/116;tr=[0,2,-3,-1,4,0,2][n-1]
    pr=[[57,60,64],[53,57,60],[60,64,67],[55,59,62]]
    k=np.sin(2*np.pi*np.cumsum(120*np.exp(-T(.3)*22)+46)/SR)*np.exp(-T(.3)*10)
    cp=np.convolve(rng.normal(0,1,int(.16*SR)),[.5,.5],'same')*np.exp(-T(.16)*24);ht=np.diff(rng.normal(0,1,int(.05*SR)+1))*np.exp(-T(.05)*80)
    b=0
    while b*bt<D:
        c=pr[(b//4)%4];t=b*bt
        add(m,k*.55,t); 
        if b%2: add(m,cp*.16,t)
        for h in range(2): add(m,ht*.05,t+h*bt/2+(.25*0))
        for s in range(4):
            nt=c[[0,2,1,2][s]]+12+tr;tt=T(.28);add(m,(np.sin(2*np.pi*hz(nt)*tt)+.35*np.sin(4*np.pi*hz(nt)*tt))*np.exp(-tt*13)*.13,t+s*bt/4)
        tt=T(bt*.9);add(m,np.tanh(2*np.sin(2*np.pi*hz(c[0]-24+tr)*tt))*np.exp(-tt*3)*.2,t)
        if b%4==0:
            tt=T(bt*4);add(m,sum(np.sin(2*np.pi*hz(x+tr)*tt) for x in c)*np.minimum(1,tt/.05)*np.exp(-tt*.8)*.05,t)
        b+=1
    e=np.convolve(np.abs(V),np.ones(4410)/4410,'same');m*=1-.45*np.clip(e/.05,0,1)
    f=int(.25*SR); 
    if n!=1: m[-f:]*=np.linspace(1,0,f)
    S=np.zeros(N)
    last=-1
    for t,kd in json.load(open(f'v/{n}_sfx.json')):
        if kd=='type':
            for i in range(9): add(S,ht*.12,t+i*.09)
            continue
        if kd not in('ding','snap','tick') and t-last<.12: continue
        last=t
        if kd=='pop': tt=T(.09);add(S,np.sin(2*np.pi*np.cumsum(420+900*tt/.09)/SR)*np.exp(-tt*38)*.22,t)
        elif kd=='whoosh': tt=T(.26);w=np.convolve(rng.normal(0,1,len(tt)),np.ones(14)/14,'same');add(S,w*np.sin(np.pi*tt/.26)**2*.28,t-.08)
        elif kd=='tick': tt=T(.06);add(S,np.sin(2*np.pi*1500*tt)*np.exp(-tt*70)*.3,t)
        elif kd=='ding': tt=T(.7);add(S,(np.sin(2*np.pi*1046*tt)+np.sin(2*np.pi*1568*tt))*np.exp(-tt*6)*.13,t)
        elif kd=='snap': add(S,cp*.5,t);add(S,cp*.4,t+.07)
        elif kd=='type1': add(S,ht*.1,t)
    for nm,x in(('meta',V+S+m*.30),('tt',V+S)):
        x=np.tanh(x*.95);x=x/np.abs(x).max()*.92
        w=wave.open(f'o/{n}_{nm}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype(np.int16).tobytes());w.close()
for n in map(int,sys.argv[1].split(',')): mk(n)
