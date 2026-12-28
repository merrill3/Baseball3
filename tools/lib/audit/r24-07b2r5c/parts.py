# 7b2r5c: what each piece of the choice is worth in tries of 100, and whether the luck is real or our ruler's error (Statcast's own distance beside the spot on the chart).   python3 -W ignore parts.py > out/parts.txt
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from choice import *
from race import read
def sim(d,c=0.,a=0.,S=0.,turn=.45,hi=None,reps=40):   # the game's own arms, legs and spots on these flies; c: seconds more on the clock; hi: c for launch over 50 alone
    T=O=N=0
    for _ in range(reps):
        x=d.copy(); n=len(x); x['arm']=[R.choice(AR[p]) for p in x.pos]; x['v']=R.choice(SPD,n); m,ang,_=ruler(x); m=m.values-(.45-turn)*np.clip((np.asarray(ang)-30)/90,0,1)+R.choice(rs,n)+R.choice(sp,n)+(c if hi is None else np.where(x.la.values>50,hi,c))+S*R.standard_normal(n); w=m+R.choice(J,n)>x.ask.values+a; o=w&(R.random(n)>1/(1+np.exp(-np.clip(m/.07,-60,60)))); T+=w.sum(); O+=o.sum(); N+=n
    return 100*T/N,100*O/T
print("MLB's flies through the game's parts: tries of 100, outs of 100 tries (MLB did %.1f, %.1f)"%(100*M.went.mean(),100*M.o.sum()/M.went.sum()))
F=SETS[1:]
def row(n,**k): r=sim(M,**k); print('  %-58s %.1f %.1f | '%(n,*r)+' '.join('%s %+.1f'%(w,sim(M[f(M)],reps=12,**k)[0]-100*M[f(M)].went.mean()) for w,f in F)+'  (less MLB)',flush=True)
row('part A as built'); row('luck .35 alone',S=.35); row('the clock .08 s shorter alone',c=-.08); row('he asks .04 s more alone',a=.04); row('luck and clock',S=.35,c=-.08); row('all three',S=.35,c=-.08,a=.04)
row("the turn at 570's fitted .34 (not the ruled .45) alone",turn=.34); row('the turn at .34 and luck .35',turn=.34,S=.35); row('the turn at .34, luck .35, over 50 degrees .12 shorter',turn=.34,S=.35,c=0.,hi=-.12+.0)
# is the luck the ruler's?
mp=pd.read_pickle('/root/w9/m.pkl')[['ab','hit_distance_sc']].drop_duplicates('ab'); q=M.merge(mp,on='ab',how='left'); q=q[q.hit_distance_sc.notna()]; e=(q.hit_distance_sc-q.far); print("\nStatcast's distance less the chart's spot, ft: %s (10 25 50 75 90), sd without the far 2 of 100 %.1f; %d of %d flies have it"%(pct(e,'%.0f'),e[(e>e.quantile(.01))&(e<e.quantile(.99))].std(),len(q),len(M)))
z=q.copy(); f=z.hit_distance_sc/z.far; ok=(e.abs()<60); z.loc[ok,'x']*=f[ok]; z.loc[ok,'y_']*=f[ok]; z2=fin(z.drop(columns=['s'])); print('  seconds to spare by the one less the other: sd %.2f, middle %+.2f; the spread of plays %.2f (chart) %.2f (Statcast)'%((z2.m.values-q.m.values).std(),np.median(z2.m.values-q.m.values),q.m.std(),z2.m.std()))
h=q.copy(); h['x']=(q.x.values+z2.x.values)/2; h['y_']=(q.y_.values+z2.y_.values)/2; h=fin(h)
for n,d in (('the chart (as all above)',q.reset_index(drop=True)),("Statcast's distance",z2),('the two halved',h)):
    p,l=read(d); f=fitp(d.s.values,d.went.values*1.); print('  %-26s clock %+.2f asks %+.2f luck %.2f | ll %.1f | half go at %+.2f, width %.2f'%(n,*p,l,*f))
b=q.reset_index(drop=True); o=b.la<=50; n=len(b)
for w,k in (('launch 50 or less',b.la<=50),('over 50',b.la>50)):
    for nm_,d in (('chart',b),('Statcast',z2),('halved',h)): p,l=read(d[k.values]); print('  %-18s %-9s clock %+.2f asks %+.2f luck %.2f | ll %.1f | off by %s ft'%(w,nm_,*p,l,pct(e.reset_index(drop=True)[k],'%.0f')))
