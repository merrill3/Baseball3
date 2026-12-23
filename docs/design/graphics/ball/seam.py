# The seam of a baseball as a true curve on a sphere (inches). No Blender here: numpy and scipy only.
#   python seam.py            prints the measurements (curve, stitches, how many seams pass for each spin axis)
# Ball frame: the two narrow necks sit at +z (seams running along y) and -z (seams running along x);
# the middles of the wide horseshoes are at +y, -y (one cover piece) and +x, -x (the other piece).
import numpy as np
CIRC=9.125                     # around the ball: the middle of the rule's 9 to 9 1/4 inches
R=CIRC/(2*np.pi); NECK=1.1875  # narrowest gap, seam to seam along the leather (published cover dimension, 1 3/16 in)
N_ST=108                       # double stitches: 108 on each side of the slit, 216 legs
A=NECK/2/R
def curve(B,n=20000):
    t=np.linspace(0,4*np.pi,n,endpoint=False); th=np.pi/2-(np.pi/2-A)*np.cos(t); ph=t/2+B*np.sin(2*t)
    return np.stack([np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)],1)
def even(p,n):                 # the same curve, resampled at equal steps of length
    q=np.vstack([p,p[:1]]); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]
    u=np.linspace(0,s[-1],n,endpoint=False); o=np.stack([np.interp(u,s,q[:,i]) for i in range(3)],1); return o/np.linalg.norm(o,axis=1)[:,None],s[-1]*R
def bend(p):                   # how hard the seam turns within the leather (geodesic curvature, 1/inch)
    L=np.linalg.norm(np.roll(p,-1,0)-p,axis=1).mean(); t=(np.roll(p,-1,0)-np.roll(p,1,0))/(2*L); k=(np.roll(p,-1,0)-2*p+np.roll(p,1,0))/L**2
    return np.einsum('ij,ij->i',k,np.cross(p,t))/R
def fit():                     # the free shape number: the smoothest seam (least total bending squared) with that neck
    best=min((float((bend(even(curve(b,6000),3000)[0])**2).mean()*even(curve(b,6000),3000)[1]),b) for b in np.arange(.30,.56,.01)); return best[1]
B=.41                          # the smoothest seam with that neck, from fit() (Claude's default)
P,LEN=even(curve(B),17280)     # 160 samples a stitch
T=np.roll(P,-1,0)-np.roll(P,1,0); T/=np.linalg.norm(T,axis=1)[:,None]; SIDE=np.cross(P,T); PITCH=LEN/N_ST
AXES={'four':(0,0,1),'two':(1,0,0),'slider':(1,1,0),'curve':(0,0,1)}   # spin axis in the ball frame
def on(s,d):                   # the point s inches along the seam and d inches to its side, as a unit vector, with the seam's direction
    i=(np.asarray(s)/LEN*len(P)); j=np.floor(i).astype(int); f=(i-j)[...,None]; j%=len(P); k=(j+1)%len(P)
    p=P[j]*(1-f)+P[k]*f; q=SIDE[j]*(1-f)+SIDE[k]*f; a=np.asarray(d)[...,None]/R; o=p*np.cos(a)+q*np.sin(a); return o/np.linalg.norm(o,axis=-1)[...,None]
def crossings(ax):
    ax=np.array(ax,float); ax/=np.linalg.norm(ax); h=P@ax; return int(((h>0)!=(np.roll(h,-1)>0)).sum())
if __name__=='__main__':
    from scipy.spatial import cKDTree
    n=len(P); tr=cKDTree(P); arc=np.arange(n)*LEN/n
    far=[]                     # the narrowest gap anywhere, between stretches of seam more than 3 inches apart along it
    for i in range(0,n,40):
        g=np.abs(arc-arc[i]); g=np.minimum(g,LEN-g); far.append(np.arccos(np.clip(P[g>3]@P[i],-1,1)).min()*R)
    rng=np.random.default_rng(1); v=rng.normal(size=(200000,3)); v/=np.linalg.norm(v,axis=1)[:,None]; j=tr.query(v)[1]; one=(np.einsum('ij,ij->i',v,SIDE[j])>0).mean()
    print(f'diameter {2*R:.3f} in, around {CIRC} in\nseam length {LEN:.2f} in, {N_ST} double stitches, one every {PITCH:.3f} in')
    print(f'narrowest gap {min(far):.3f} in (target {NECK})\ncover pieces split the leather {one*100:.1f} / {100-one*100:.1f} (a real cover is two equal pieces)')
    k=np.abs(bend(even(curve(B),3000)[0])); print(f'tightest turn: radius {1/k.max():.2f} in; smoothest shape number {fit():.2f}, used {B}')
    for a in('four','two','slider'): print(a,'axis: seams crossing the ball\'s equator per turn',crossings(np.array(AXES[a],float)+[1e-4,2e-4,-1e-4]))
