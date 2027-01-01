import sys,json,subprocess,numpy as np,soundfile as sf,os
from playwright.sync_api import sync_playwright
mode,f=sys.argv[1],sys.argv[2];c=json.load(open(f));n=c['slug'];j=json.load(open(f'tmp/{n}.json'));D=j['D'];F=int(D*30)
def audio(ev):
    v,_=sf.read(f'tmp/{n}.wav');SR=24000;N=int(F/30*SR);V=np.zeros(N);V[:min(N,len(v))]=v[:N];r=np.random.default_rng(3);T=lambda d:np.arange(int(d*SR))/SR
    def add(b,s,t):
        i=max(0,int(t*SR));k=min(N,i+len(s))
        if i<N:b[i:k]+=s[:k-i]
    hz=lambda m:440*2**((m-69)/12);M=np.zeros(N);bt=60/92;ch=[[57,64,72],[53,60,69],[60,67,76],[55,62,71]];b=0
    while b*bt<D:
        t=b*bt;cc=ch[(b//4)%4];k=T(.25);add(M,np.sin(2*np.pi*np.cumsum(95*np.exp(-k*24)+46)/SR)*np.exp(-k*12)*(.5 if b%2==0 else .0),t)
        if b%2:h=T(.12);add(M,np.convolve(r.normal(0,1,len(h)),np.ones(3)/3,'same')*np.exp(-h*30)*.13,t)
        for q in range(2):x=T(.5);add(M,(np.sin(2*np.pi*hz(cc[(b+q)%3]+12)*x)+.3*np.sin(4*np.pi*hz(cc[(b+q)%3]+12)*x))*np.exp(-x*7)*.12,t+q*bt/2)
        if b%4==0:
            x=T(bt*4);add(M,sum(np.sin(2*np.pi*hz(z)*x) for z in cc)*np.minimum(1,x/.2)*np.exp(-x*.5)*.05,t);add(M,np.sin(2*np.pi*hz(cc[0]-12)*x)*np.exp(-x*.9)*.2,t)
        b+=1
    e=np.convolve(np.abs(V),np.ones(2400)/2400,'same');M*=1-.5*np.clip(e/.05,0,1);M[-SR//2:]*=np.linspace(1,0,SR//2);S=np.zeros(N)
    for t,k in ev:
        if k=='pop':x=T(.09);add(S,np.sin(2*np.pi*np.cumsum(500+900*x/.09)/SR)*np.exp(-x*40)*.13,t)
        elif k=='whoosh':x=T(.28);add(S,np.convolve(r.normal(0,1,len(x)),np.ones(10)/10,'same')*np.sin(np.pi*x/.28)**2*.25,t-.08)
        elif k=='click':x=T(.05);add(S,r.normal(0,1,len(x))*np.exp(-x*140)*.3,t)
        elif k=='ding':x=T(.8);add(S,(np.sin(2*np.pi*1046*x)+np.sin(2*np.pi*1568*x))*np.exp(-x*6)*.12,t)
        elif k=='send':x=T(.3);add(S,np.sin(2*np.pi*np.cumsum(500+1500*x)/SR)*np.exp(-x*9)*.18,t)
        elif k=='rewind':x=T(1.4);add(S,np.sin(2*np.pi*np.cumsum(900-450*x+120*np.sin(50*x))/SR)*np.sin(np.pi*x/1.4)*.06,t)
        elif k=='type':
            for i in range(14):x=T(.03);add(S,r.normal(0,1,len(x))*np.exp(-x*180)*.13,t+i*.09)
    X=V*1.0+S+M*.42;X=np.tanh(X);X=X/np.abs(X).max()*.9;sf.write(f'tmp/{n}_mix.wav',X,SR)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']);g=b.new_page(viewport=dict(width=1080,height=1920));er=[];g.on('pageerror',lambda e:er.append(str(e)));g.goto('file://'+os.path.abspath('story.html'))
    ev=g.evaluate('([c,j])=>start(c,j)',[c,j]);g.evaluate('document.fonts.ready');print(er)
    if mode=='sheet':
        ts=[0,.6]+[D*(i+.5)/18 for i in range(18)]
        for i,t in enumerate(ts):g.evaluate('t=>render(t)',t);g.screenshot(path=f'tmp/s{i:02d}.jpg',type='jpeg',quality=85)
        subprocess.run('ffmpeg -v error -y -i tmp/s%02d.jpg -vf scale=324:-1,tile=7x3 tmp/sheet.jpg',shell=True);print(er)
    else:
        audio(ev);o=f"out/str_{n}.mp4"
        q=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -framerate 30 -c:v mjpeg -i - -i tmp/{n}_mix.wav -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -c:a aac -b:a 160k -ar 44100 -af loudnorm=I=-15:TP=-1.5 -movflags +faststart -shortest {o}'.split(),stdin=subprocess.PIPE)
        for i in range(F):g.evaluate('t=>render(t)',i/30);q.stdin.write(g.screenshot(type='jpeg',quality=92))
        q.stdin.close();q.wait();print(o,er)
