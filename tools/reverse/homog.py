import cv2, numpy as np, json, sys
FR="./frames"
def load(i): return cv2.imread(f"{FR}/f{i+1:04d}.png",0)
sift=cv2.SIFT_create(nfeatures=2500, contrastThreshold=0.02)
bf=cv2.BFMatcher()
def seg(a,b,name):
    out=[]; H_acc=np.eye(3); prev=load(a); kp0,d0=sift.detectAndCompute(prev,None)
    for i in range(a+1,b+1):
        cur=load(i); kp1,d1=sift.detectAndCompute(cur,None)
        H=None; inl=0
        if d0 is not None and d1 is not None and len(kp0)>8 and len(kp1)>8:
            m=bf.knnMatch(d0,d1,k=2); good=[x for x,y in (p for p in m if len(p)==2) if x.distance<0.75*y.distance]
            if len(good)>=8:
                p0=np.float32([kp0[g.queryIdx].pt for g in good]); p1=np.float32([kp1[g.trainIdx].pt for g in good])
                H,mask=cv2.findHomography(p0,p1,cv2.RANSAC,3.0)
                inl=int(mask.sum()) if mask is not None else 0
        if H is None or inl<8: H=np.eye(3); ok=False
        else: ok=True
        H_acc=H@H_acc
        out.append(dict(f=i,t=i/30,inl=inl,ok=ok,H=H_acc.tolist(),Hstep=H.tolist()))
        prev=cur; kp0,d0=kp1,d1
    json.dump(out,open(f"./h_{name}.json","w"))
    ok=sum(o['ok'] for o in out); print(name,a,b,"ok frames",ok,"/",len(out),"min inl",min(o['inl'] for o in out))
if __name__=="__main__":
    segs={"s3app":(241,330),"s9app":(870,1018),"s10push":(1022,1169),"s1b":(62,199),"s1a":(0,60),"s2logo":(201,238)}
    for n,(a,b) in segs.items(): seg(a,b,n)
