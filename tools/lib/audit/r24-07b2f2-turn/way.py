# 7b2f2: the way to the ball by band, link by link (way.sh; low balls, hl's hits, plain ball): how much sooner or later our man has it with one link changed, how far he then runs, and what the change does to the seconds our clock is off Savant's estimate. Then where the gaps' lateness sits: by exit speed, by how the ball comes (air, roll).   python3 -W ignore way.py
import sys; sys.argv=['x']; from lib48 import *; from lib import BANDS
h=pd.read_pickle('/root/w/hl.pkl'); f=lambda n:(lambda o:o[o.who>=0].set_index('i'))(pd.DataFrame(np.fromfile('/root/w/t/%s.f32'%n,'f4').reshape(-1,32).astype('f8'),columns=CC)); P={n:f(n) for n in ('pl','w_first','w_speed','w_back','w_turf','w_roll')}
j=J[(J.kind=='b2')&(J.y>=2024)&(J.low==1)].set_index('ab')[['pp','w','tr']]; b=P['pl'].copy(); k=b.index.astype(int); 
for c in ('p','ab','ev','la','h'): b[c]=h[c].values[k]
b=b.join(j,on='ab',how='inner'); b=b[~b.index.duplicated()]
def off(o,w,y):
    m=(o.t+o.xfer+.5*share(np.degrees(np.arccos(np.clip(((o.x-o.sx)*(-o.x)+(o.yy-o.sy)*(127.28-o.yy))/np.maximum(1e-6,np.hypot(o.x-o.sx,o.yy-o.sy)*np.hypot(o.x,127.28-o.yy)),-1,1))),30,120)+o.back2-o.ready-o.bat2).values; z=np.average(y,weights=w); a,c=-3.,5.
    for _ in range(26): e=(a+c)/2; a,c=(a,e) if np.average(Phi((m+e-.08)/.14),weights=w)>=z else (e,c)
    return (a+c)/2
N=['w_first','w_speed','w_back','w_turf','w_roll']; print('our man has it, s; he runs, ft; ball at the glove, ft/s | sooner by (s): first step .2 s sooner, 1.5 ft/s faster, no loss straight in or back, grass 5 for 10, infield roll 12 for 17 | seconds our clock is short of Savant\'s estimate (-: we have it too late): as it is, then with each')
for n,u,v in BANDS+[('gaps, under 90 mph',10,24),('gaps, 90 to 100',10,24),('gaps, 100 up',10,24),('gaps, 80 deg up',10,24)]:
    q=b[(b.p>=u)&(b.p<v)] if not n.startswith('gaps') else b[b.p.abs().between(u,v)]
    if '90 mph' in n: q=q[q.ev<90]
    if '90 to' in n: q=q[q.ev.between(90,100)]
    if '100 up' in n: q=q[q.ev>=100]
    if '80 deg' in n: q=q[q.ang>=80]
    i=q.index; w,y=q.w.values,q.pp.values; print('%-20s %.2f %3.0f %3.0f |'%(n,q.t.median(),q.ft.median(),q.vball.median()),' '.join('%.2f'%(q.t-P[x].reindex(i).t).mean() for x in N),'|',' '.join('%+.2f'%off((P[x].reindex(i) if x!='pl' else q).fillna(0),w,y) for x in ['pl']+N),'| %d'%len(q))
