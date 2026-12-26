import cv2,numpy as np,sys
F="/tmp/claude-0/s/664154073996/scratchpad/ref/churchill/frames"
out=sys.argv[1];cols=int(sys.argv[2]);tw=int(sys.argv[3]);fr=[int(x) for x in sys.argv[4:]]
th=tw*9//16;t=[]
for f in fr:
    im=cv2.resize(cv2.imread(f"{F}/f{f+1:04d}.jpg"),(tw,th),interpolation=cv2.INTER_AREA)
    cv2.rectangle(im,(0,0),(tw,16),(0,0,0),-1);cv2.putText(im,f"f{f} {f/30:.2f}s",(3,12),cv2.FONT_HERSHEY_SIMPLEX,0.4,(0,255,255),1,cv2.LINE_AA);t.append(im)
while len(t)%cols:t.append(np.zeros_like(t[0]))
cv2.imwrite(out,np.vstack([np.hstack(t[i:i+cols]) for i in range(0,len(t),cols)]),[cv2.IMWRITE_JPEG_QUALITY,85])
