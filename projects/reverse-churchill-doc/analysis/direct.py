import cv2,numpy as np,json
F="/tmp/claude-0/s/664154073996/scratchpad/ref/churchill/frames"
cuts=[0,123,235,362,643,808,1069,1124,1221,1444,1664,1787,1932,2085,2245,2380,2603,2787]
sift=cv2.SIFT_create(1500);bf=cv2.BFMatcher()
def g(f):return cv2.cvtColor(cv2.resize(cv2.imread(f"{F}/f{f+1:04d}.jpg"),(640,360)),cv2.COLOR_BGR2GRAY)
cam=json.load(open("analysis/camera.json"))
out={}
for i in range(17):
    a,b=cuts[i],cuts[i+1]-1
    # chain of 15-frame-step SIFT for robustness
    step=max(5,(b-a)//12);fs=list(range(a,b,step))+[b]
    M=np.eye(3);pts=[(a,1.0,0.0,0.0)]
    for p,q in zip(fs[:-1],fs[1:]):
        A,B=g(p),g(q);k1,d1=sift.detectAndCompute(A,None);k2,d2=sift.detectAndCompute(B,None)
        T=None
        if d1 is not None and d2 is not None and len(k1)>8 and len(k2)>8:
            m=[x for x,y in bf.knnMatch(d1,d2,k=2) if x.distance<0.75*y.distance]
            if len(m)>10:
                s=np.float32([k1[x.queryIdx].pt for x in m]);d=np.float32([k2[x.trainIdx].pt for x in m])
                A2,_=cv2.estimateAffinePartial2D(s,d,method=cv2.RANSAC,ransacReprojThreshold=3)
                if A2 is not None:T=np.vstack([A2,[0,0,1]])
        if T is None: pts.append((q,None,None,None));continue
        M=T@M;sc=np.sqrt(abs(np.linalg.det(M[:2,:2])));c=M@np.array([320,180,1])
        pts.append((q,float(sc),float((c[0]-320)/640),float((c[1]-180)/360)))
    out[i]=pts
    ok=[p for p in pts if p[1] is not None]
    print(f"shot{i:2d} {a}-{b} n_ok={len(ok)}/{len(pts)} end scale={ok[-1][1]:.3f} dx={ok[-1][2]*100:+.1f}% dy={ok[-1][3]*100:+.1f}%  curve:",[round(p[1],3) for p in ok][::2])
json.dump(out,open("analysis/direct.json","w"))
