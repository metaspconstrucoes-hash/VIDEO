import cv2,numpy as np,json
F="/tmp/claude-0/s/664154073996/scratchpad/ref/churchill/frames"
cuts=[0,123,235,362,643,808,1069,1124,1221,1444,1664,1787,1932,2085,2245,2380,2603,2787]
cam=json.load(open("analysis/camera.json"))
W,H=640,360
def g(f):return cv2.GaussianBlur(cv2.resize(cv2.imread(f"{F}/f{f+1:04d}.jpg"),(W,H),interpolation=cv2.INTER_AREA),(0,0),1.5)
def psnr(a,b):
    m=np.mean((a.astype(float)-b.astype(float))**2);return 99 if m==0 else 10*np.log10(255**2/m)
def warp(im,s,dx,dy):
    A=np.float32([[s,0,(1-s)*W/2+dx*W],[0,s,(1-s)*H/2+dy*H]]);return cv2.warpAffine(im,A,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
print("shot | baseline(no move) | linear model(first->last) | measured-per-frame model")
for si in [0,1,2,10,11,16,9,15]:
    t=np.array(cam[str(si)]);a=int(t[0,0]);b=int(t[-1,0]);n=len(t)
    A=g(a);res=[]
    for k in (n//4,n//2,3*n//4):
        f=int(t[k,0]);T=g(f)
        base=psnr(A,T)
        ls,ldx,ldy=[1+(t[-1,1]-1)*k/(n-1),t[-1,2]*k/(n-1),t[-1,3]*k/(n-1)]
        lin=psnr(warp(A,ls,ldx,ldy),T)
        mea=psnr(warp(A,t[k,1],t[k,2],t[k,3]),T)
        res.append((base,lin,mea))
    r=np.mean(res,0);print(f"{si:2d} | {r[0]:.1f} dB | {r[1]:.1f} dB | {r[2]:.1f} dB")
