import cv2, numpy as np, sys
# usage: sheet.py out cols tw frame1 frame2 ...  (frame numbers are 0-based time index)
out=sys.argv[1]; cols=int(sys.argv[2]); tw=int(sys.argv[3]); fr=[int(x) for x in sys.argv[4:]]
th=int(tw*16/9); tiles=[]
for f in fr:
    im=cv2.imread(f"./frames/f{f+1:04d}.png"); im=cv2.resize(im,(tw,th),interpolation=cv2.INTER_AREA)
    cv2.rectangle(im,(0,0),(tw,22),(0,0,0),-1); cv2.putText(im,f"f{f} {f/30:.2f}s",(4,16),cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,255,255),1,cv2.LINE_AA); tiles.append(im)
while len(tiles)%cols: tiles.append(np.zeros_like(tiles[0]))
rows=[np.hstack(tiles[i:i+cols]) for i in range(0,len(tiles),cols)]
cv2.imwrite(out,np.vstack(rows),[cv2.IMWRITE_JPEG_QUALITY,88])
