import json, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
S="."
names=["s4_ticketed","s4_rsvp","s5_stack","s6a_create","s6b_sched","s6c_page","s7_ticket","s8_phone"]
out={}
fig,ax=plt.subplots(len(names),4,figsize=(18,2.6*len(names)))
for r,n in enumerate(names):
    d=json.load(open(f"{S}/t_{n}.json")); fr=sorted(int(k) for k,v in d.items() if v['ok'])
    rows=[]
    a0=None
    for f in fr:
        c=np.array(d[str(f)]['corners']); cx,cy=c.mean(0)
        area=0.5*abs(np.dot(c[:,0],np.roll(c[:,1],-1))-np.dot(c[:,1],np.roll(c[:,0],-1)))
        if a0 is None: a0=area
        top=c[1]-c[0]; rot=np.degrees(np.arctan2(top[1],top[0]))
        wtop=np.linalg.norm(c[1]-c[0]); wbot=np.linalg.norm(c[2]-c[3])
        rows.append((f,cx,cy,area,rot,wtop,wbot))
    R=np.array(rows); out[n]=R.tolist()
    t=R[:,0]/30; 
    ax[r,0].plot(t,R[:,1]);ax[r,0].set_title(n+" cx");ax[r,1].plot(t,R[:,2]);ax[r,1].set_title("cy")
    ax[r,2].plot(t,np.sqrt(R[:,3]/R[0,3]));ax[r,2].set_title("scale (rel first)");ax[r,3].plot(t,R[:,4]);ax[r,3].set_title("rot")
    for a in ax[r]:a.grid(alpha=.3)
plt.tight_layout();plt.savefig(f"{S}/obj_curves.png",dpi=50)
json.dump(out,open(f"{S}/obj_curves.json","w"))
