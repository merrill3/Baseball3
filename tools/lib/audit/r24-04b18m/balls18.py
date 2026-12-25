# Balls the bats met inside the fair core, as they left the bat, those past the lines too.   python3 balls18.py N OUT.f32 SEASON.s15 ..
import sys,numpy as np; q=np.concatenate([np.fromfile(f,'<f4').reshape(-1,20) for f in sys.argv[3:]]); r=np.random.default_rng(18); q=q[r.permutation(len(q))[:int(sys.argv[1])]]; L=q[:,4]; p=np.round(q[:,19],1)   # pull there: minus is the pull side
np.c_[np.round(np.maximum(20,q[:,12]),1),np.round(np.clip(q[:,11],-80,89),1),np.where(L>0,-p,p),L].astype('<f4').tofile(sys.argv[2]); 
if len(sys.argv)>3 and not __import__('os').path.exists(sys.argv[2]+'.aa'): (q[:,11]-q[:,10]).astype('<f4').tofile(sys.argv[2]+'.aa')   # launch less the off-centre part, for BALL.bend's W
print(len(q),'balls, %.1f %% past the lines off the bat'%(100*(abs(p)>45).mean()))
