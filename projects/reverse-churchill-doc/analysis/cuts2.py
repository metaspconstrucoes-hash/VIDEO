import cv2,numpy as np,json
F="/tmp/claude-0/s/664154073996/scratchpad/ref/churchill/frames"
N=2787;prev=None;rows=[]
for i in range(1,N+1):
    im=cv2.imread(f"{F}/f{i:04d}.jpg");s=cv2.resize(im,(160,90),interpolation=cv2.INTER_AREA)
    g=cv2.cvtColor(s,cv2.COLOR_BGR2GRAY).astype(np.float32)
    h=cv2.calcHist([s],[0,1,2],None,[8,8,8],[0,256]*3);h=cv2.normalize(h,h).flatten()
    if prev is not None:
        rows.append((i-1,float(np.mean(np.abs(g-prev[0]))),float(cv2.compareHist(h,prev[1],cv2.HISTCMP_BHATTACHARYYA)),float(g.mean())))
    prev=(g,h)
json.dump(rows,open("analysis/diffs.json","w"))
d=np.array([r[1] for r in rows]);hd=np.array([r[2] for r in rows])
print("median",np.median(d),np.percentile(d,95),np.percentile(d,99))
for k in np.argsort(-d)[:70].tolist() if False else sorted(np.argsort(-d)[:70].tolist()):
    print(f"{rows[k][0]}->{rows[k][0]+1} t={(rows[k][0]+1)/30:.2f} d={d[k]:.1f} h={hd[k]:.2f} L={rows[k][3]:.0f}")
