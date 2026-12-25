# refit18.py on balls of an arm with its own spray noise (NOISE: BAT.sprayNoise, BASE: SWING.sprayBase; fit15.py's `ready` takes 23 and .78, n11's, for granted) and MLB's directions with home moved (prep15.py with 125.99, 205.67).
#   SCR=.. NOISE=30 BASE=0 python3 refit18b.py ARM-SEED[,..] FLIGHT.json FREE_LETTERS 'W=.7,...' ..
import os,sys; H0=os.path.abspath(__file__).rsplit('/',2)[0]; sys.path.insert(0,H0+'/r24-04b18m'); import numpy as np, refit18 as R, fits15 as F; N,B=float(os.environ['NOISE']),float(os.environ['BASE'])
def ready(names): O=F.ours(names,True) if hasattr(F,'ours') else __import__('ours15').ours(names,True); O['own']=O.noise/(N*(B+(1-B)*np.minimum(1,O.u.abs().clip(1e-6)))); return O[np.isfinite(O.own)].reset_index(drop=True)
F.ready=ready
if __name__=='__main__':
    src=open(R.__file__).read(); exec(compile(src[src.index("if __name__"):].replace('start,(names','R.start,(names').replace('F.job2','F.job2'),'refit','exec'),dict(vars(R),R=R,__name__='__main__'))
