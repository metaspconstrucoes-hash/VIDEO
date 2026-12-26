import cv2,numpy as np,json
clips=[(0,27),(28,50),(51,74),(75,99),(100,123),(124,153),(154,180),(181,209),(210,329)]
sift=cv2.SIFT_create(1500)
def gray(f):
    g=cv2.cvtColor(cv2.imread(f"frames/f{f+1:04d}.png"),cv2.COLOR_BGR2GRAY)
    if f>=210: g=cv2.convertScaleAbs(g,alpha=4)
    return g
mask=np.full((1280,720),255,np.uint8);mask[250:420,480:720]=0;mask[520:600,60:660]=0;mask[550:820,250:470]*=1
res={}
for i,(a,b) in enumerate(clips):
    G=[gray(f) for f in range(a,b+1)];kp=[sift.detectAndCompute(g,mask) for g in G]
    bf=cv2.BFMatcher();M=np.eye(3);rows=[(a,1.0,0.0,0.0,0.0)]
    for k in range(1,len(G)):
        (k0,d0),(k1,d1)=kp[k-1],kp[k]
        try:
            m=bf.knnMatch(d0,d1,k=2);good=[x for x,y in m if x.distance<0.75*y.distance]
            p0=np.float32([k0[x.queryIdx].pt for x in good]);p1=np.float32([k1[x.trainIdx].pt for x in good])
            A,inl=cv2.estimateAffinePartial2D(p0,p1,method=cv2.RANSAC,ransacReprojThreshold=2.0)
            T=np.vstack([A,[0,0,1]])
        except Exception as e: T=np.eye(3)
        M=T@M  # maps frame a -> frame a+k
        s=np.hypot(M[0,0],M[1,0]);rot=np.degrees(np.arctan2(M[1,0],M[0,0]))
        c=M@np.array([360,640,1.0]);rows.append((a+k,float(s),float(rot),float(c[0]-360),float(c[1]-640)))
    res[i]=rows
    r=rows[-1];print(f"clip{i} f{a}-{b} n={len(G)} end scale {r[1]:.3f} rot {r[2]:.2f} dx {r[3]:.1f} dy {r[4]:.1f}")
json.dump(res,open("camera.json","w"))
