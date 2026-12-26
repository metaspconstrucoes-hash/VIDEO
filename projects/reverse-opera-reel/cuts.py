import cv2,numpy as np,json
N=330;prev=None;rows=[]
for i in range(N):
    im=cv2.imread(f"frames/f{i+1:04d}.png");s=cv2.resize(im,(180,320),interpolation=cv2.INTER_AREA)
    g=cv2.cvtColor(s,cv2.COLOR_BGR2GRAY).astype(np.float32)
    h=cv2.calcHist([s],[0,1,2],None,[8,8,8],[0,256]*3);h=cv2.normalize(h,h).flatten()
    if prev is not None:
        rows.append((i,float(np.mean(abs(g-prev[0]))),float(cv2.compareHist(h,prev[1],cv2.HISTCMP_BHATTACHARYYA)),float(g.mean())))
    prev=(g,h)
json.dump(rows,open("diffs.json","w"))
for r in rows:
    if r[1]>6 or r[2]>0.25: print(f"f{r[0]-1}->f{r[0]} d={r[1]:.1f} h={r[2]:.2f} luma={r[3]:.0f}")
