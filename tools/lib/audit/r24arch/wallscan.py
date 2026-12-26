# Arms of 4b25's catch levers on MLB's hard flies from eleven plain-walled parks (state.md 521a).   python3 -I wallscan.py BPKL DIR..   (each DIR: o0..3.f32 of toss25.js)
import pandas as pd,numpy as np,sys
b=pd.read_pickle(sys.argv[1]); P=['SD','SEA','LAD','NYM','WSH','STL','ATL','PHI','CIN','MIL','TEX']; b['h']=b.events.isin(['single','double','triple']); b['hr']=b.events=='home_run'
c='i code who t x y lr lt ld wt wh fence hr caught lfx lfy cfx cfy rfx rfy'.split(); L=[25,30,35,40,50.01]
def rd(d): t=pd.DataFrame(np.concatenate([np.fromfile(d+'/o%d.f32'%k,'<f4').reshape(-1,20) for k in range(4)]),columns=c); t['i']=t.i.astype(int); return t[t.code>0]
g0=rd(sys.argv[2]); room=(g0.fence-g0.lr).groupby(g0.i).mean(); u=b[b.home_team.isin(P)].join(room.rename('room')).dropna(subset=['room']); u['L']=pd.cut(u.launch_angle,L,right=False,labels=['25','30','35','40+']); u['D']=pd.cut(u.room,[-999,0,15,30,60,999],labels=['over','0-15','15-30','30-60','60+'])
def row(n,x): s=x[~x.hr.astype(bool)]; print('%-26s hr %.3f all %.4f |'%(n,x.hr.mean(),s.h.mean()),' '.join('%.3f'%v for v in s.groupby('L',observed=False).h.mean()),'| homers',' '.join('%.3f'%v for v in x.groupby('L',observed=False).hr.mean()),'| hits of all',' '.join('%.3f'%v for v in x.groupby('L',observed=False).h.mean()))
row('MLB',u.assign(hr=u.hr.astype(bool))); e=lambda h: b.home_team.isin(P)
hv=u.index%2==0; row(' half',u[hv]); row(' other half',u[~hv]); print('balls',len(u),u.L.value_counts(sort=False).to_dict())
for d in sys.argv[2:]: t=rd(d); x=t[['i','code','hr']].merge(u[['L','D']],left_on='i',right_index=True); x['h']=x.code.between(8,10); x['hr']=x.hr>0; row(d.split('/')[-1],x)
f=lambda x,q: ' '.join('%.3f'%v for v in q.groupby(x.L,observed=False).mean())
print('caught or thrown out, by launch: MLB',f(u,1.-(u.h|u.hr)),'| triples for 100: %.2f'%((u.events=='triple').mean()*100))
for d in sys.argv[2:]: t=rd(d); x=t[['i','code','hr']].merge(u[['L']],left_on='i',right_index=True); print('%-10s'%d.split('/')[-1],f(x,1.-(x.code>=8)),'| %.2f'%((x.code==10).mean()*100))
