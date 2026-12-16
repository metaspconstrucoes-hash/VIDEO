import cv2, numpy as np, json, sys
N=1255; prev=None; rows=[]
for i in range(1,N+1):
    im=cv2.imread(f"{sys.argv[1]}/f{i:04d}.png"); g=cv2.cvtColor(cv2.resize(im,(180,320),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(np.float32)
    h=cv2.calcHist([cv2.resize(im,(180,320))],[0,1,2],None,[8,8,8],[0,256]*3); h=cv2.normalize(h,h).flatten()
    if prev is not None:
        d=float(np.mean(np.abs(g-prev[0]))); hd=float(cv2.compareHist(h.astype(np.float32),prev[1].astype(np.float32),cv2.HISTCMP_BHATTACHARYYA))
        rows.append((i-1,i,d,hd,float(g.mean())))
    prev=(g,h)
json.dump(rows,open(sys.argv[2],"w"))
d=np.array([r[2] for r in rows]); hd=np.array([r[3] for r in rows])
print("median diff",np.median(d),"p95",np.percentile(d,95))
idx=np.argsort(-d)[:45]
for k in sorted(idx): print(f"frame {rows[k][1]-1:4d}->{rows[k][1]-1+1:4d} t={ (rows[k][1]-1)/30:6.3f}s diff={d[k]:6.2f} hist={hd[k]:.3f} luma={rows[k][4]:.0f}")
