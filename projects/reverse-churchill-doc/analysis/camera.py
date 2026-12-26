import cv2,numpy as np,json
F="/tmp/claude-0/s/664154073996/scratchpad/ref/churchill/frames"
cuts=[0,123,235,362,643,808,1069,1124,1221,1444,1664,1787,1932,2085,2245,2380,2603,2787]
W,H=640,360
def gray(f):return cv2.cvtColor(cv2.resize(cv2.imread(f"{F}/f{f+1:04d}.jpg"),(W,H),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
res={}
for si in range(len(cuts)-1):
    a,b=cuts[si],cuts[si+1]
    M=np.eye(3);track=[(a,1.0,0.0,0.0,0)]
    prev=gray(a)
    for f in range(a+1,b):
        cur=gray(f)
        p0=cv2.goodFeaturesToTrack(prev,400,0.01,8)
        ok=False
        if p0 is not None and len(p0)>12:
            p1,st,_=cv2.calcOpticalFlowPyrLK(prev,cur,p0,None,winSize=(21,21),maxLevel=3)
            g=st.ravel()==1
            if g.sum()>12:
                A,inl=cv2.estimateAffinePartial2D(p0[g],p1[g],method=cv2.RANSAC,ransacReprojThreshold=2.0)
                if A is not None:
                    T=np.vstack([A,[0,0,1]]);M=T@M;ok=True
        s=np.sqrt(abs(np.linalg.det(M[:2,:2])));
        # centre displacement: where frame centre maps
        c=M@np.array([W/2,H/2,1]);
        track.append((f,float(s),float((c[0]-W/2)/W),float((c[1]-H/2)/H),float(np.degrees(np.arctan2(M[1,0],M[0,0])))))
        prev=cur
    res[si]=track
    t=np.array(track);n=len(t)
    print(f"shot{si:2d} f{a}-{b-1} ({(b-a)/30:.2f}s) scale {t[0,1]:.3f}->{t[-1,1]:.3f}  dx {t[-1,2]*100:+.1f}% dy {t[-1,3]*100:+.1f}%  rot {t[-1,4]:+.1f}")
json.dump(res,open("analysis/camera.json","w"))
