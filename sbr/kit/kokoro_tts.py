import sys, soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
k = Kokoro("models/kokoro-v1.0.onnx", "models/voices-v1.0.bin")
voice, speed, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
lines = [l.strip() for l in open(sys.argv[4]) if l.strip()]
chunks=[]; sr=24000; bounds=[]; t=0.0
for l in lines:
    a, sr = k.create(l, voice=voice, speed=speed, lang="en-us")
    # trim edge silence
    nz = np.where(np.abs(a)>0.01)[0]
    a = a[max(0,nz[0]-480):nz[-1]+960] if len(nz) else a
    gap = np.zeros(int(sr*0.22), dtype=a.dtype)
    bounds.append((round(t,3), round(t+len(a)/sr,3), l)); t += (len(a)+len(gap))/sr
    chunks += [a, gap]
sf.write(out, np.concatenate(chunks), sr)
import json; json.dump(bounds, open(out+".json","w"), indent=1)
print(round(t,2), "s")
