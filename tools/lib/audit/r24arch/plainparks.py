# MLB's eleven plain-walled parks beside the same balls in our field (state.md 520d).   python3 -I plainparks.py DIR
import pandas as pd,numpy as np,sys
S=sys.argv[1]; b=pd.read_pickle(S+'/b.pkl'); P=['SD','SEA','LAD','NYM','WSH','STL','ATL','PHI','CIN','MIL','TEX']; b['h']=b.events.isin(['single','double','triple']); b['hr']=b.events=='home_run'; b['pl']=b.home_team.isin(P)
c='i code who t x y lr lt ld wt wh fence hr caught lfx lfy cfx cfy rfx rfy'.split(); t=pd.DataFrame(np.concatenate([np.fromfile(S+'/o%d.f32'%k,'<f4').reshape(-1,20) for k in range(4)]),columns=c); t['i']=t.i.astype(int); t=t[t.code>0].join(b[['launch_speed','launch_angle','pull','pl']],on='i'); t['h']=t.code.between(8,10); t['late']=(t.caught==1)&(t.wt>0)&(t.t>t.wt+.005); t['h2']=t.h|t.late
L=[25,30,35,40,50.01]; f=lambda d,k:' '.join('%.3f'%d[d.launch_angle.between(x,y,inclusive='left')][k].mean() for x,y in zip(L[:-1],L[1:]))
m=b[b.pl]; print('MLB plain parks   homers %.3f stay-in %.4f |'%(m.hr.mean(),m[~m.hr].h.mean()),f(m[~m.hr],'h'))
for n,u in (('the same balls ours',t[t.pl]),('all MLB balls ours',t)): s=u[u.hr==0]; print(n,'homers %.3f stay-in %.4f, wall bug mended %.4f |'%(u.hr.mean(),s.h.mean(),s.h2.mean()),f(s,'h'),'| mended',f(s,'h2'))
