import sys, cv2, numpy as np
from batch3 import *
T = {'d3': [0, 1.9, 4.2, 7.0, 8.3, 11.1, 13.4], 'd1': [0, 1.9, 4.2, 7.2, 8.3, 10.7, 11.9], 't': [0, 2.3, 3.2, 7.6, 8.6, 9.4, 10.6]}
rows = []
for i in map(int, sys.argv[1:]):
    n, d, f, e, _ = ALL3[i](); k = 't' if i in (0, 4, 6) else ('d1' if i == 5 else 'd3')
    ims = []
    for t in T[k]:
        still(n, t, f); ims.append(cv2.resize(cv2.imread(f"stills/{n}_{t:05.2f}.png")[60:1500], (330, 440), interpolation=cv2.INTER_AREA))
    rows.append(np.hstack(ims)); print(n, d)
cv2.imwrite(f's3_{sys.argv[1]}.jpg', np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 88])
