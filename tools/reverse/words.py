import cv2, numpy as np, json
FR="./frames"
def f(i): return cv2.imread(f"{FR}/f{i+1:04d}.png").astype(np.float32)
def words(ref,y0,y1,thr=205,gap=14,x0=60,x1=700):
    im=f(ref)[y0:y1]; m=(im.min(2)>thr); col=m.sum(0)>0; xs=np.nonzero(col)[0]; xs=xs[(xs>=x0)&(xs<x1)]
    groups=[]; s=xs[0]; p=xs[0]
    for x in xs[1:]:
        if x-p>gap: groups.append((s,p)); s=x
        p=x
    groups.append((s,p)); return groups
def mass(i,y0,y1,g,bgsub):
    im=f(i)[y0:y1]; lum=im.mean(2); 
    a,b=g; return float(np.clip(lum[:,a:b+1]-bgsub[:,a:b+1],0,255).sum())
def curve(name,ref,y0,y1,a,b,x0=60,x1=700,gap=14,thr=205):
    G=words(ref,y0,y1,thr,gap,x0,x1); print(name,"words x-ranges",G)
    out=[]
    for i in range(a,b):
        im=f(i)[y0:y1]; lum=im.mean(2); bg=np.median(lum,axis=1,keepdims=True)*np.ones_like(lum)
        out.append([i]+[float(np.clip(lum[:,s:e+1]-bg[:,s:e+1],0,255).sum()) for s,e in G])
    out=np.array(out); fin=out[:,1:].max(0)
    for k,(s,e) in enumerate(G):
        v=out[:,1+k]/fin[k]; 
        def first(th): 
            idx=np.nonzero(v>th)[0]; return round(out[idx[0],0]/30,3) if len(idx) else None
        print(f"  word{k} x{s}-{e}: 10%@{first(.1)} 50%@{first(.5)} 90%@{first(.9)}")
    return G
curve("build",566,282,330,531,575)
curve("sell",680,215,285,652,700)
