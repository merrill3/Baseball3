# 7b2g1d: the eight reaches set again on 600,000 swings (each type's misses hang on its own reach alone; the fit's sample had too few sweepers and splitters).   python3 -W ignore reach.py FROM TO
import os; os.chdir('../r24-07b2g1b'); import sys; sys.path.insert(0,'.'); from door import *
p=json.load(open('out/door-%s.json'%sys.argv[1])); d=swings(600000,seed=21); write(d); ty=np.array(d.pitch_type.map(TM)); T8=list(NT); ms=lambda q:np.array([100*((c:=told(d,run(setup(q),'rch')).c.values)[ty==t]==0).mean() if False else 0 for t in range(8)])
def ms(q): c=told(d,run(setup(q),'rch')).c.values; return np.array([100*((c[ty==t]==0).mean()-(d.c.values[ty==t]==0).mean()) for t in range(8)])
r=ms(p); print('before',dict(zip(T8,r.round(2))))
for it in range(2):
    h={**p,**{'r'+t:p['r'+t]*1.03 for t in T8}}; s=(ms(h)-r)/.03; p={**p,**{'r'+t:round(p['r'+t]*(1-float(a/b)),4) for t,a,b in zip(T8,r,s)}}; r=ms(p); print('after',dict(zip(T8,r.round(2))),{t:round(p['r'+t],3) for t in T8})
json.dump(p,open('out/door-%s.json'%sys.argv[2],'w'),indent=0)
