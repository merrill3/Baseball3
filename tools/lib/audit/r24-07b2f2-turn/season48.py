# 7b2f2 (548): Part 3's season rows, MLB beside our played seasons (rec48.js), places as written, an outfielder's hits only, Montreal and Denver out: doubles and triples by direction, low and 14 to 28; every runner's play on doubles and singles; outs on the bases.   python3 -W ignore season48.py "SEEDS" ARM ..   (the first arm is the base)
from adv import *
P=json.load(open('/root/w/parks.json'))['id'] if __import__('os').path.exists('/root/w/parks.json') else None
r=lambda v,k='%4.0f':' '.join(k%x if x==x else '   .' for x in v); S=sys.argv[1].split(); A=sys.argv[2:]
m=pd.read_pickle('/root/w/b.pkl'); m=m[(m.pos>=7)&m.h.between(1,3)&~m.dgr&~m.fan&~m.home_team.isin(['COL','MTL'])&m.y.isin([2024,2025,2026])].copy(); m['code']=m.h; m['L']=~m.R*1; m['sp']=m.p; m['none']=m.b==0; m['only1']=m.b==1; m['f1']=(m.h>1)&(m.post_bat_score>m.bat_score)
def ours(a):
    d=hits(a,S); d=d[~d.park.isin(OUT)].copy(); d['R']=d.L==0; d['none']=(d.r1==0)&(d.r2==0)&(d.r3==0); d['only1']=(d.r1>0)&(d.r2==0)&(d.r3==0); d['f1']=(d.code>1)&(d.t1==4); return d
OUT=eval(open('/root/w/outparks').read()); D={'MLB':m,**{a:ours(a) for a in A}}; G=len(S)*2435*2
E8=[(1,-46,-42),(1,-42,-38),(1,38,42),(1,42,46),(0,-46,-42),(0,-42,-38),(0,38,42),(0,42,46)]; IN=[(-24,-12),(-12,12),(12,24),(-38,-32),(32,38)]; HB=[(-47,-38),(-24,-12),(12,24),(38,47)]; T3=[(-47,-38),(-24,24),(38,47)]
cut=lambda d,a,b:d[(d.sp>=a)&(d.sp<b)]; X=lambda d,k=2:100*(d.code>=k).mean() if len(d)>9 else np.nan; er=lambda d:100*(max((d.code>=2).mean()*(1-(d.code>=2).mean()),1e-4)/max(len(d),1))**.5
print('of 100 hits an outfielder has, nobody on, launch -25 to 14: doubles up: right-handers -46 -42 38 42, left-handers | left gap, center, right gap, -38, 32 | launch 14 to 28: left line, gap, gap, right line | triples low: left line, gaps, right line | a runner on first only scores on a double up: the same')
for n,d in D.items():
    q=d[d.none&d.la.between(-25,14)]; h=d[d.none&d.la.between(14,28)]; f=d[d.only1&d.la.between(-25,14)]
    print('%-6s'%n,r([X(cut(q[q.R==bool(R)],a,b)) for R,a,b in E8]),'|',r([X(cut(q,*t)) for t in IN]),'|',r([X(cut(h,*t)) for t in HB]),'|',r([X(cut(q,*t),3) for t in T3],'%4.1f'),'|',r([100*cut(f,*t).f1.mean() for t in T3]))
    if n in A: print('  error',r([er(cut(q[q.R==bool(R)],a,b)) for R,a,b in E8]),'|',r([er(cut(q,*t)) for t in IN]),'|',r([er(cut(h,*t)) for t in HB]))
print('\ndoubles up of 100 hits, every launch, all bases, by 8 degrees from -48'); B=np.arange(-48,49,8)
for n,d in D.items(): k=pd.cut(d.sp,B); print('%-6s'%n,r([X(d[k==i]) for i in k.cat.categories]))
print('\nour seasons: on doubles: the runner from first scores, all launches (he is on, of 100); the batter: triples of 100 doubles up | on singles: first to third, second open; second to home | outs at the bases of 1,000 hits: at second, third, home | singles, doubles, triples a team-game; bases an outfielder threw at')
for a in A:
    d=D[a]; g=d[d.err==0]; x=g[(g.code==2)&(g.r1>0)]; y=g[(g.code==1)&(g.r1>0)&(g.r2==0)]; z=g[(g.code==1)&(g.r2>0)&(g.r1==0)&(g.r3==0)]; print('%-6s'%a,'%.1f (%.1f) | %.1f | %.1f; %.1f | %s | %s | %s'%(100*(x.t1==4).mean(),50/len(x)**.5,100*(d[d.code>1].code==3).mean(),100*(y.t1>=3).mean(),100*(z.t2==4).mean(),r([1000*(g.outb==b).mean() for b in (2,3,4)],'%.1f'),r([(d.code==k).sum()/G for k in (1,2,3)],'%.3f'),r([1000*(g.thr==b).mean() for b in (2,3,4)],'%.0f')))
print('\nfirst to third on a single, second open, low, of 100 by the angle of his run to third (0 60 80 100 120 up); runners'); 
for a in A: d=D[a]; y=d[(d.err==0)&(d.code==1)&(d.r1>0)&(d.r2==0)&(d.la<14)]; k=pd.cut(y.a3,[-1,60,80,100,120,181]); print('%-6s'%a,r([100*(y[k==i].t1>=3).mean() for i in k.cat.categories]),'|',' '.join('%d'%(k==i).sum() for i in k.cat.categories))
