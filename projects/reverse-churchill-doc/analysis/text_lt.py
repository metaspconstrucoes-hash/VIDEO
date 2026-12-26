import cv2,numpy as np,json
F="/tmp/claude-0/s/664154073996/scratchpad/ref/churchill/frames"
out=[]
# ROI left name block, right name block (screen px)
R={"L":(100,320,360,410),"R":(700,320,1060,410)}   # x0,y0,x1,y1  (verified on f900)
for f in range(790,1240):
    im=cv2.imread(f"{F}/f{f+1:04d}.jpg");g=im.min(axis=2)
    row={"f":f}
    for k,(x0,y0,x1,y1) in R.items():
        m=(g[y0:y1,x0:x1]>228)
        row[k]=int(m.sum())
        if m.sum()>30:
            ys,xs=np.where(m);row[k+"bb"]=[int(xs.min()+x0),int(ys.min()+y0),int(xs.max()+x0),int(ys.max()+y0)]
    out.append(row)
json.dump(out,open("analysis/lt.json","w"))
prevL=0
for r in out:
    if r["f"]%6==0 or True:
        pass
# print transitions
for r in out:
    if (r["f"]%3==0 and r["f"]<880) or (r["f"]%3==0 and 1030<r["f"]<1080) or r["f"] in range(1115,1240,10): print(r)
