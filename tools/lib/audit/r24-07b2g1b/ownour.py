# 7b2g1c point 2: our hitters' own place, direction, climb and pulled low balls in the sandbox (every hitter drawn often), beside MLB's true spreads.   python3 -W ignore ownour.py POINT..
from door import *
d=swings(400000,seed=31); write(d); X=np.column_stack(steps(d.gap.values,GB)+[d.ins,d.z,d.ins*(d.gap>4),d.z*(d.gap>4),d.pfx_z*12,d.R*1.,d.same*1.,d.R*d.same*1.])
def own(e):
    q=np.random.default_rng(1).integers(0,2,len(e)); o={}
    for c,w in (('front',e.c>0),('ad',e.c>0),('aa',e.c==2),('la',e.c==2),('ev',e.c==2)): w=w&e[c].notna(); v=fit(e[c].values[w],[X[w.values,j] for j in range(X.shape[1])])[1]; t=pd.DataFrame(dict(h=e.hid[w],q=q[w],v=v)).groupby(['h','q']).v.agg(['mean','size']).unstack(); o[c]=t['mean'][(t['size']>=60).all(axis=1)]
    w=(e.c==2)&(e.la<10); t=pd.DataFrame(dict(h=e.hid[w],q=q[w],v=100.*(e.land[w]>15))).groupby(['h','q']).v.agg(['mean','size']).unstack(); o['lowpull']=t['mean'][(t['size']>=20).all(axis=1)]
    c=lambda a,b:(lambda j:(np.cov(j.iloc[:,0],j.iloc[:,3])[0,1]+np.cov(j.iloc[:,1],j.iloc[:,2])[0,1])/2)(a.join(b,rsuffix='b',how='inner')); s={k:np.sqrt(max(c(a,a),0)) for k,a in o.items()}; k=lambda a,b:c(o[a],o[b])/max(s[a]*s[b],1e-9)
    return s,k('front','ad'),k('front','aa'),k('ad','aa'),len(o['ad'])
if __name__=='__main__':
    print('MLB (own.py): place 3.27 direction 4.20 climb 3.57 launch 4.37 exit 2.13 low balls pulled past 15 8.0; place-direction .49 direction-climb .19')
    for nm in sys.argv[1:]: s,a,b,c,n=own(told(d,run({} if nm=='base' else setup(json.load(open('out/door-%s.json'%nm))),'own'))); print('%-6s hitters %d'%(nm,n),{k:round(float(v),2) for k,v in s.items()},'place-direction %.2f place-climb %.2f direction-climb %.2f'%(a,b,c),flush=True)
