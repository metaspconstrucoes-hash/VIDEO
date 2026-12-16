import cv2, numpy as np, json
FR="./frames"
def load(i): return cv2.imread(f"{FR}/f{i+1:04d}.png",0)
sift=cv2.SIFT_create(nfeatures=3000, contrastThreshold=0.015); bf=cv2.BFMatcher()
def feats(i,mask=None): return sift.detectAndCompute(load(i),mask)
def step(kpA,dA,kpB,dB):
    if dA is None or dB is None or len(kpA)<8 or len(kpB)<8: return None,0
    m=bf.knnMatch(dA,dB,k=2); good=[x for x,y in (p for p in m if len(p)==2) if x.distance<0.8*y.distance]
    if len(good)<8: return None,len(good)
    pA=np.float32([kpA[g.queryIdx].pt for g in good]); pB=np.float32([kpB[g.trainIdx].pt for g in good])
    H,mask=cv2.findHomography(pA,pB,cv2.RANSAC,2.5)
    inl=int(mask.sum()) if mask is not None else 0
    return (H if inl>=8 else None),inl
def track(anchor,a,b,roi,name):
    x,y,w,h=roi; mk=np.zeros((1280,720),np.uint8); mk[max(0,y-6):y+h+6,max(0,x-6):x+w+6]=255
    box=np.float32([[x,y],[x+w,y],[x+w,y+h],[x,y+h]]).reshape(-1,1,2)
    res={}
    kpa,da=feats(anchor,mk); res[anchor]=dict(ok=True,inl=999,corners=box.reshape(4,2).tolist())
    # forward
    Hacc=np.eye(3); kp0,d0=kpa,da; ok_chain=True
    for i in range(anchor+1,b+1):
        kp1,d1=feats(i); H,inl=step(kp0,d0,kp1,d1)
        if H is None: res[i]=dict(ok=False,inl=inl,corners=None); ok_chain=False; break
        Hacc=H@Hacc; res[i]=dict(ok=True,inl=inl,corners=cv2.perspectiveTransform(box,Hacc).reshape(4,2).tolist()); kp0,d0=kp1,d1
    # backward
    Hacc=np.eye(3); kp1,d1=kpa,da
    for i in range(anchor-1,a-1,-1):
        kp0,d0=feats(i); H,inl=step(kp1,d1,kp0,d0)   # maps frame i+1 -> i
        if H is None: res[i]=dict(ok=False,inl=inl,corners=None); break
        Hacc=H@Hacc; res[i]=dict(ok=True,inl=inl,corners=cv2.perspectiveTransform(box,Hacc).reshape(4,2).tolist()); kp1,d1=kp0,d0
    json.dump({str(k):v for k,v in sorted(res.items())},open(f"./t_{name}.json","w"))
    okf=[k for k,v in res.items() if v['ok']]; print(name,"tracked",min(okf),"..",max(okf),"(",len(okf),"frames )")
if __name__=="__main__":
    jobs=[("s4_ticketed",345,332,409,(137,406,214,224)),("s4_rsvp",345,332,409,(392,494,215,224)),
          ("s5_stack",440,412,481,(113,449,495,253)),("s6a_create",510,481,530,(132,248,456,543)),
          ("s6b_sched",560,529,577,(119,392,485,496)),("s6c_page",600,576,652,(88,411,541,372)),
          ("s7_ticket",690,650,702,(220,464,249,338)),("s8_phone",740,698,800,(150,360,420,700))]
    for n,an,a,b,roi in jobs: track(an,a,b,roi,n)
