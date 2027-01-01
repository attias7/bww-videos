import sys,json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
c=json.load(open(sys.argv[1]));k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
t=.06;ch=[np.zeros(int(24000*t),np.float32)];L=[]
for i,l in enumerate(c["lines"]):
    a,sr=k.create(l.replace("SetToRank","Set to Rank"),voice=c["voice"],speed=c["speed"],lang="en-us")
    z=np.where(np.abs(a)>.012)[0];a=a[max(0,z[0]-200):z[-1]+700]
    g=np.zeros(int(sr*(.20 if i not in(1,) else .32)),np.float32)
    L.append([round(t,3),round(t+len(a)/sr,3),l]);t+=(len(a)+len(g))/sr;ch+=[a,g]
ch.append(np.zeros(int(24000*.7),np.float32));sf.write(f"tmp/{c['slug']}.wav",np.concatenate(ch),24000)
json.dump({"L":L,"D":t+.7},open(f"tmp/{c['slug']}.json","w"));print(round(t+.7,2),L)
