import cv2, numpy as np, json
FR="./frames"
def f(i): return cv2.imread(f"{FR}/f{i+1:04d}.png").astype(np.float32)
bands={"build":(525,600,250,360),"sell":(646,700,200,330),"s9":(868,1022,280,640)}
out={}
for n,(a,b,y0,y1) in bands.items():
    r=[]
    for i in range(a,b):
        im=f(i)[y0:y1]; B,G,R=im[...,0],im[...,1],im[...,2]
        gr=G-0.5*(R+B); br=(R+G+B)/3
        m=(gr>22)&(G>150)
        ys,xs=np.nonzero(m)
        r.append((i,int(m.sum()),float(xs.mean()) if len(xs) else -1,int(xs.min()) if len(xs) else -1,int(xs.max()) if len(xs) else -1,float(ys.mean()+y0) if len(xs) else -1))
    out[n]=r
json.dump(out,open("./wave.json","w"))
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig,ax=plt.subplots(3,2,figsize=(18,9))
for k,(n,r) in enumerate(out.items()):
    r=np.array(r); t=r[:,0]/30
    ax[k,0].plot(t,r[:,1]);ax[k,0].set_title(n+" green px")
    x=np.where(r[:,2]>0,r[:,2],np.nan); ax[k,1].plot(t,x);ax[k,1].plot(t,np.where(r[:,3]>0,r[:,3],np.nan),alpha=.4);ax[k,1].plot(t,np.where(r[:,4]>0,r[:,4],np.nan),alpha=.4);ax[k,1].set_title(n+" x centroid/min/max")
    for a in ax[k]:a.grid(alpha=.3)
plt.tight_layout();plt.savefig("./wave.png",dpi=55)
