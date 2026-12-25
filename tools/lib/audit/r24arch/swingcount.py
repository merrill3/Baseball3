# MLB swings by height within each count (state.md 509b).   python3 -I swingcount.py
import pandas as pd,numpy as np,glob; from multiprocessing import Pool
W='pitch_type swing plate_x plate_z strikes balls bunt'.split()
def load(p): d=pd.read_csv(p,sep='\t',usecols=lambda c:c in W,low_memory=False); return d
with Pool(4) as p: d=pd.concat(p.map(load,sorted(glob.glob('/root/b3-audit/ruled/pitches-202[56]-*'))))
for c in W[1:]: d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
d['t']=d.pitch_type.replace({'KC':'CU'}); H=[1,1.5,2,2.5,2.9,3.2,3.6,4.2]; c=d[(d.t=='CU')]; z=c[(c.balls==0)]; print('curves on 0-0: %.3f, mean height in %.1f; 0-2: %.1f in'%(((c.balls==0)&(c.strikes==0)).mean(),12*z[z.strikes==0].plate_z.mean(),12*z[z.strikes==2].plate_z.mean()))
d=d[d.plate_x.abs()<.9]; d['h']=pd.cut(d.plate_z,H,right=False)
print('swing share by height',H); C={'0-0':(d.balls==0)&(d.strikes==0),'behind (2-0 3-0 3-1)':d.balls-d.strikes>=2,'1 strike':d.strikes==1,'2 strikes':d.strikes==2,'all':d.strikes>=0}
R={}
for n,m in C.items():
    for t in('FF','SL','CU','CH'): x=d[m&(d.t==t)]; g=x.groupby('h',observed=True).swing.mean().values; R[n,t]=g; print('%-22s %s'%(n,t),' '.join('%.2f'%v for v in g),'peak',H[int(np.argmax(g))])
# centre of the swing curve: height where share weighted equally over heights, .1 ft bins 0.5 to 4.6, by count
print('middle of the swing zone, ft (equal weight a height), and tallest share'); e=np.arange(.4,4.8,.2)
for n,m in C.items():
    o=[]
    for t in('FF','SI','SL','ST','CU','CH','FS'): x=d[m&(d.t==t)]; k=pd.cut(x.plate_z,e,labels=False); g=x.groupby(k).swing.agg(['mean','size']); g=g[g['size']>=30]; mid=e[g.index.astype(int)]+.1; o.append('%s %.2f/%.2f'%(t,(mid*g['mean']).sum()/g['mean'].sum(),g['mean'].max()))
    print('%-22s'%n,'  '.join(o))
# taken out: each count weighted as four-seamers' counts, curves
