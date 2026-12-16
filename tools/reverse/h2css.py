import numpy as np
def h_to_matrix3d(H):
    """2D homography (x'=H x, pixel coords, origin top-left) -> CSS matrix3d() string. Use with transform-origin:0 0."""
    H=np.asarray(H,float); H=H/H[2,2]
    m=[H[0,0],H[1,0],0,H[2,0], H[0,1],H[1,1],0,H[2,1], 0,0,1,0, H[0,2],H[1,2],0,1]
    return "matrix3d("+",".join(f"{v:.8g}" for v in m)+")"
