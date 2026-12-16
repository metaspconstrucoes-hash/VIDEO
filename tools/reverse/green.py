import cv2, numpy as np, json
FR="./frames"
res=[]
for i in range(1255):
    im=cv2.imread(f"{FR}/f{i+1:04d}.png"); hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
    m=((hsv[...,0]>=38)&(hsv[...,0]<=75)&(hsv[...,1]>110)&(hsv[...,2]>140)).astype(np.uint8)
    ys,xs=np.nonzero(m); n=len(xs)
    res.append((i,n, float(xs.mean()) if n else -1, float(ys.mean()) if n else -1, int(xs.min()) if n else -1, int(xs.max()) if n else -1))
json.dump(res,open("./green.json","w"))
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
r=np.array(res); fig,ax=plt.subplots(3,1,figsize=(18,9),sharex=True)
ax[0].plot(r[:,0]/30,r[:,1]);ax[0].set_ylabel("green px");ax[1].plot(r[:,0]/30,np.where(r[:,2]>0,r[:,2],np.nan));ax[1].set_ylabel("x centroid");ax[2].plot(r[:,0]/30,np.where(r[:,3]>0,r[:,3],np.nan));ax[2].set_ylabel("y centroid")
for a in ax:a.grid(alpha=.3); a.set_xticks(range(0,43,2))
plt.tight_layout();plt.savefig("./green.png",dpi=55)
