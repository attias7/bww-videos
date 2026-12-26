import sys,json,subprocess,time
from playwright.sync_api import sync_playwright
import wave
def dur(n):
    w=wave.open(f'v/{n}.wav');return w.getnframes()/w.getframerate()+(.45 if n!='1' else .08)
mode,ns=sys.argv[1],sys.argv[2].split(',')
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files'])
    for n in ns:
        pg=b.new_page(viewport=dict(width=1080,height=1920));err=[]
        pg.on('pageerror',lambda e:err.append(str(e)))
        pg.goto('file:///home/claude/w/eng.html');D=dur(n)
        sfx=pg.evaluate('([n,w,d])=>start(n,w,d)',[n,json.load(open(f'v/{n}_t.json')),D]);pg.evaluate('document.fonts.ready');json.dump(sfx,open(f'v/{n}_sfx.json','w'))
        if mode=='sheet':
            k=20;ts=[0]+[D*(i+.6)/(k-1) for i in range(k-1)]
            for i,t in enumerate(ts): pg.evaluate('t=>render(t)',t);pg.screenshot(path=f's/{n}_{i:02d}.jpg',type='jpeg',quality=85)
            subprocess.run(f'ffmpeg -v error -y -i s/{n}_%02d.jpg -vf scale=360:-1,tile=10x2 s/sheet{n}.jpg',shell=True)
        else:
            f=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -framerate 30 -c:v mjpeg -i - -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -r 30 o/{n}_t.mp4'.split(),stdin=subprocess.PIPE)
            t0=time.time()
            for i in range(int(D*30)): pg.evaluate('t=>render(t)',i/30);f.stdin.write(pg.screenshot(type='jpeg',quality=92))
            f.stdin.close();f.wait();subprocess.run(f'mv o/{n}_t.mp4 o/{n}_v.mp4',shell=True);print(n,'done',round(time.time()-t0))
        print(n,round(D,2),err);pg.close()
