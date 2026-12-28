# 7b2g1f parts 2 and 5: sinkers' four cells, MLB beside a point: place and direction, 10 50 90, whole and by strikes, side, the pitcher's sliders to that side, the bat's speed against the hitter's own; the miss with pitchers and hitters redrawn; and what the cell costs left-handed hitters against left-handers.   python3 -W ignore cell.py POINT [2026]
import os; os.chdir('../r24-07b2g1b'); import sys; sys.path.insert(0,'.'); from door import *
nm=sys.argv[1]; Y=(2026,) if '2026' in sys.argv else (2024,2025); F=swings(None,Y); F['same']=F.same.astype(bool); keep=(F.k==1)|(~F.R&F.same); d=F[keep].reset_index(drop=True); PR=['RvR','RvL','LvL','LvR']; Q=[.1,.5,.9]; ES=[]
write(d); 
for s in (1,2,3): ES.append(told(d,run({**setup(json.load(open('out/door-%s.json'%nm))),'seed':s},'ce')))
pr=((~d.R)*2+(~d.same)*1).values; i=(d.bat_speed>=50).values; own=d.groupby(['batter','R']).bat_speed.transform('mean'); a=pd.read_pickle('/root/w/setfor.pkl')[['pitcher','stand','pitch_type']]; sl=a.pitch_type.isin(['SL','ST','SV']).groupby([a.pitcher,a.stand=='R']).mean(); d['sl']=sl.reindex(pd.MultiIndex.from_arrays([d.pitcher,d.R])).values
def row(l,m):
    o=[]
    for p in range(4):
        w=m&(d.k==1).values&(pr==p)&i; v=w&(d.c>0).values&d.ad.notna().values
        if v.sum()<250: o.append('%-52s'%'too few'); continue
        A=d.front[v].quantile(Q).values; B=d.ad[v].quantile(Q).values; a_=np.mean([e.front[w&(e.c>0).values].quantile(Q).values for e in ES],0); b_=np.mean([e.ad[w&(e.c>0).values].quantile(Q).values for e in ES],0); o.append('%s %s ; %s %s'%(T(A,'%3.0f'),T(a_-A,'%+4.1f'),T(B,'%+3.0f'),T(b_-B,'%+4.1f')))
    print('  %-26s %s'%(l,' | '.join(o)))
print('##',nm,Y,'| sinkers touched: MLB\'s place 10 50 90, ours less it; MLB\'s direction, ours less it |',' | '.join(PR)); T1=np.ones(len(d),bool); row('all',T1); [row('%d strikes'%s,(d.strikes==s).values) for s in range(3)]; [row('side %g to %g'%(u,v),d.ins.between(u,v).values) for u,v in ((-3,-.6),(-.6,-.2),(-.2,.2),(.2,.6),(.6,3))]; [row(l,m.values) for l,m in (('sliders under 15 %',d.sl<.15),('15 to 25 %',d.sl.between(.15,.25)),('25 % up',d.sl>.25))]
if nm: r=d.bat_speed-own; [row(l,m.values) for l,m in (('bat 3 mph under the usual',r<-3),('within 3',r.abs()<=3),('3 over',r>3))]
rng=np.random.default_rng(4); e=ES[0]; print('the miss in direction, middle and 10th, all of the cell; error with pitchers redrawn; hitters redrawn; and the 10 pitchers with most left out')
for p in range(4):
    v=(d.k==1).values&(pr==p)&i; z=pd.DataFrame(dict(p=d.pitcher[v].values,b=d.batter[v].values,m=np.where((d.c[v]>0),d.ad[v],np.nan),o=np.where(e.c[v]>0,e.ad[v],np.nan))); f=lambda q:np.array([np.nanquantile(q.o,x)-np.nanquantile(q.m,x) for x in (.5,.1)]); o=[]
    for key in ('p','b'): ix=list(z.groupby(key).indices.values()); o.append(np.std([f(z.iloc[np.concatenate([ix[j] for j in rng.integers(0,len(ix),len(ix))])]) for _ in range(150)],axis=0))
    t=z.p.value_counts().index[:10]; print('  %s %s | %s | %s | %s'%(PR[p],T(f(z),'%+.2f'),T(o[0],'%.2f'),T(o[1],'%.2f'),T(f(z[~z.p.isin(t)]),'%+.2f')))
print('left v left, ours less MLB: misses of 100 swings, fouls of 100 touched, direction middle, exit speed fair 10 50 90, balls 95 up of 100 fair, where fair balls land: pull, middle, other way of 100')
L=lambda D,c:(D.la if c=='la' else D.ev) if 'ev' in D else (D.launch_angle if c=='la' else D.launch_speed)
for l,m in (('sinkers',(d.k==1).values&(pr==2)),('all other kinds',(d.k!=1).values&(pr==2)),('ALL left v left',pr==2)):
    def st(D,pl):
        D=D[m]; t=D[D.c>0]; f=D[(D.c==2)]; ev=(f.ev if 'ev' in f else f.launch_speed).dropna(); g=f[pl].dropna(); g=g[g.abs()<=45]; return np.r_[100*(D.c==0).mean(),100*(t.c==1).mean(),t.ad[t.bat_speed>=50].median() if 'bat_speed' in t else t.ad.median(),np.quantile(ev,Q),100*(ev>=95).mean(),100*(g>15).mean(),100*(g.abs()<=15).mean(),100*(g<-15).mean()]
    M=st(d,'p'); E=np.mean([st(x,'land') for x in ES],0); print('  %-16s n %d | MLB %s | ours less MLB %s'%(l,m.sum(),T(M,'%.1f'),T(E-M,'%+.1f')))
N=len(F); print('share of all swings: left v left sinkers %.2f of 100, left v left %.2f; of left-handed hitters\' swings against left-handers, sinkers %.1f'%(100*((F.k==1)&~F.R&F.same).mean(),100*(~F.R&F.same).mean(),100*((F.k==1)&~F.R&F.same).sum()/(~F.R&F.same).sum()))
