# 7b2p (552), paper: the steps our own pitchers would show (the base's pitchers, kinds and pitch counts; their own draws) with a set of numbers, against the gates; and with fresh draws, how often each gate would fail by the luck of the draw.   python3 -W ignore pool52.py arms/X.json
import sys,json,os,numpy as np,pandas as pd; from shape52 import P,KD,C,lean,H
L=json.load(open(sys.argv[1])); Z=json.load(open('/root/w/z.json')); W=json.load(open(H+'/out/widths.json')); m=pd.read_pickle('/root/w/v/g-mlb.pkl')['v']; S=pd.read_pickle('/root/w/v/g-c1.pkl')['x']['S']; pl=pd.read_pickle('/root/w/v/p-c1.pkl'); pl['id']=pl.pitcher.astype('int64')*10000+pl.yr; gp=pl.set_index('id').gap
sh,sd,l,G=L['MOVE.share'],L['MOVE.speedSd'],L['MOVE.lean'],L['MOVE.gap']; r=np.random.default_rng(5); al=pd.read_pickle('/root/w/v/p-c1.pkl').set_index('id') if 0 else None; bad=[]
print('%-9s %-9s'%('','')+' '.join('%14d'%p for p in P)+'   (less MLB) | of 200 fresh pools, fails a gate')
for k in range(1,8):
    s=S[S.k==k].copy(); pid=s.id//10000; u,ix=np.unique(pid,return_inverse=True); g=gp.reindex(s.id).values if k==6 else None; dA=L['PIT.velo']-93.5; A=s.A.values
    old={'SI':.993,'FC':.95,'SL':.915,'ST':.874,'CU':.846,'FS':.9}.get(C[k]); o0={'SL':1.5,'ST':1.75,'CU':2.8}.get(C[k],0); z0=np.array([Z[str(i)].get(C[k],0) for i in pid]); left=s.s.values-(-g if k==6 else (old-1)*A+o0*z0)   # what the base shows beyond its numbers: his luck
    f=lambda z:np.percentile((-(G['to'][0]-G['to'][1]*lean(z,l)) if k==6 else (sh[C[k]]-1)*(A+dA)+sd[C[k]]*lean(z,l))+left*1.4,P)
    z=(G['from'][0]-g)/G['from'][1] if k==6 else np.array([Z[str(i)][C[k]] for i in pid]); q=f(z); M=np.array([m['step %s %d'%(KD[k],p)] for p in P]); w=np.array([W['step %s %d'%(KD[k],p)] for p in P])
    F=np.array([np.abs(f(np.clip(r.standard_normal(len(u))[ix] if k!=6 else r.standard_normal(len(s)),-3,3))-M)>w for _ in range(200)]); print('%-9s told     '%KD[k]+' '.join('%6.2f (%+.2f)%s'%(a,a-b,'*' if abs(a-b)>c else ' ') for a,b,c in zip(q,M,w))+'  | %d, by place %s'%(F.any(1).sum(),' '.join('%d'%x for x in F.sum(0))))
