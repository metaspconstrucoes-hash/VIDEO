import cv2, numpy as np, json
FR="./frames"
res=[]
for i in range(1255):
    im=cv2.imread(f"{FR}/f{i+1:04d}.png"); B,G,R=[im[...,k].astype(int) for k in range(3)]
    m=((B>225)&(G>140)&(G<215)&(R<95)&(B-R>145)).astype(np.uint8)
    n,lab,st,cen=cv2.connectedComponentsWithStats(m)
    c=[(int(s[4]),int(s[0]),int(s[1]),int(s[2]),int(s[3]),float(cen[k+1][0]),float(cen[k+1][1])) for k,s in enumerate(st[1:]) if 120<s[4]<1400 and 14<s[2]<60 and 14<s[3]<60]
    if c:
        a=max(c); res.append((i,a[0],a[1],a[2],a[3],a[4],a[5],a[6]))
json.dump(res,open("./cursor.json","w"))
r=np.array(res); print(len(r),"frames with cursor; runs:")
fr=r[:,0].astype(int); start=fr[0]; prev=fr[0]
runs=[]
for f in fr[1:]:
    if f-prev>3: runs.append((start,prev)); start=f
    prev=f
runs.append((start,prev)); print([(a,b,round(a/30,2),round(b/30,2)) for a,b in runs])
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig,ax=plt.subplots(3,1,figsize=(18,8),sharex=True); t=r[:,0]/30
ax[0].plot(t,r[:,6],".",ms=3);ax[0].set_ylabel("x");ax[1].plot(t,r[:,7],".",ms=3);ax[1].set_ylabel("y");ax[2].plot(t,r[:,1],".",ms=3);ax[2].set_ylabel("area px")
for a in ax:a.grid(alpha=.3);a.set_xticks(range(0,43,2))
plt.tight_layout();plt.savefig("./cursor.png",dpi=50)
