import json, numpy as np
from scipy.optimize import minimize
S="."
def P(n,kind):
    if kind=="out": return lambda x:1-(1-x)**n
    if kind=="in": return lambda x:x**n
    return lambda x:np.where(x<.5,0.5*(2*x)**n,1-0.5*(2*(1-x))**n)
lib={}
for n in (1,2,3,4,5):
    for k in ("in","out","inOut"): lib[f"power{n}.{k}"]=P(n,k) if n>1 or k!="in" else P(n,k)
lib["sine.inOut"]=lambda x:-(np.cos(np.pi*x)-1)/2; lib["sine.out"]=lambda x:np.sin(x*np.pi/2)
lib["expo.out"]=lambda x:(1-2**(-10*x))/(1-2**-10); lib["expo.inOut"]=lambda x:np.where(x<.5,0.5*(2**(20*x-10)),1-0.5*2**(-20*x+10))
lib["circ.out"]=lambda x:np.sqrt(1-(x-1)**2); lib["circ.inOut"]=lambda x:np.where(x<.5,(1-np.sqrt(1-(2*x)**2))/2,(np.sqrt(1-(-2*x+2)**2)+1)/2)
for s in (1.0,1.7,2.5): lib[f"back.out({s})"]=(lambda s:(lambda x:1+(s+1)*(x-1)**3+s*(x-1)**2))(s)
def bez(p,x):  # cubic-bezier(x1,y1,x2,y2) solved by bisection
    x1,y1,x2,y2=p; lo=np.zeros_like(x); hi=np.ones_like(x)
    for _ in range(40):
        m=(lo+hi)/2; bx=3*(1-m)**2*m*x1+3*(1-m)*m**2*x2+m**3
        lo=np.where(bx<x,m,lo); hi=np.where(bx>=x,m,hi)
    m=(lo+hi)/2; return 3*(1-m)**2*m*y1+3*(1-m)*m**2*y2+m**3
def fit(t,v,t0=None,t1=None):
    t=np.asarray(t,float); v=np.asarray(v,float)
    v0,v1=v[0],v[-1]; d=v1-v0; p=(v-v0)/d
    # detect true start/end (2%..98%) to normalise time
    i0=np.argmax(np.abs(p)>0.02); i1=len(p)-1-np.argmax(np.abs(p[::-1]-1)>0.02)
    ts,te=t[max(i0-1,0)],t[min(i1+1,len(t)-1)]
    x=np.clip((t-ts)/(te-ts),0,1); m=(t>=ts)&(t<=te)
    res=sorted(((float(np.sqrt(np.mean((f(x[m])-p[m])**2))),n) for n,f in lib.items()))
    best=None
    for init in ([.25,.1,.25,1],[.42,0,.58,1],[.2,.8,.2,1],[.65,0,.35,1],[0,0,.2,1]):
        r=minimize(lambda q:np.mean((bez(q,x[m])-p[m])**2),init,bounds=[(0,1),(-.5,1.5),(0,1),(-.5,1.5)],method="L-BFGS-B")
        if best is None or r.fun<best.fun: best=r
    return dict(start_s=round(float(ts),3),end_s=round(float(te),3),dur_s=round(float(te-ts),3),v0=round(float(v0),3),v1=round(float(v1),3),
                best=[(n,round(e,3)) for e,n in res[:3]],bezier=[round(float(q),3) for q in best.x],bezier_rmse=round(float(np.sqrt(best.fun)),3))
if __name__=="__main__":
    H={n:json.load(open(f"{S}/h_{n}.json")) for n in ("s3app","s10push")}
    O=json.load(open(f"{S}/obj_curves.json"))
    def hcurve(n,kind):
        d=H[n]; t=np.array([o['t'] for o in d]); out=[]
        for o in d:
            h=np.array(o['H']); c=np.array([360,640,1.0]); pc=(h@c); pc=pc[:2]/pc[2]
            out.append({"scale":np.sqrt(abs(np.linalg.det(h[:2,:2]/h[2,2]))),"x":pc[0],"y":pc[1]}[kind])
        return t,np.array(out)
    def oc(n,col):
        R=np.array(O[n]); return R[:,0]/30,R[:,col]
    jobs=[("S3 app zoom scale",hcurve("s3app","scale"),9.45,10.75),("S3 app zoom x",hcurve("s3app","x"),9.55,10.65),
          ("S10 push scale",hcurve("s10push","scale"),34.45,35.95),("S10 push y",hcurve("s10push","y"),34.15,35.9),
          ("S4 ticketed rise y",oc("s4_ticketed",2),11.07,11.5),("S6a create rise y",oc("s6a_create",2),16.12,17.2),
          ("S6b sched slide x",oc("s6b_sched",1),17.7,18.15),("S7 ticket rise y",oc("s7_ticket",2),21.8,22.3),
          ("S8 phone rise y",oc("s8_phone",2),23.4,23.95),("S8 phone scale",oc("s8_phone",3),23.3,23.9)]
    allres={}
    for name,(t,v),a,b in jobs:
        m=(t>=a)&(t<=b); 
        if name=="S8 phone scale": v=np.sqrt(v/v[m][0])
        r=fit(t[m],v[m]); allres[name]=r; print(f"{name:22s} {r['start_s']:6.2f}-{r['end_s']:6.2f} ({r['dur_s']:.2f}s) {r['v0']:8.2f}->{r['v1']:8.2f} best {r['best'][0]} | {r['best'][1]} | bezier {r['bezier']} rmse {r['bezier_rmse']}")
    json.dump(allres,open(f"{S}/ease_fits.json","w"),indent=1)
