# 7b2g4a (728), parts 1, 2, 3: the tilted bat's law, bat speed, depth.   python3 -I -W ignore part123.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib728 import *
K=['p','ad','bs','aa','la','mph','ins','z','dep']
def prep(d): d=d[~d.high&d[K].notna().all(axis=1)&(d.bs>=60)].copy(); d['off']=d.aa-d.la; d['b']=d.bs-72; d['v']=d.mph-90; return d
S=[('MLB',prep(mlb())),('ours',prep(ours())),('ours, camera',prep(ours(err=1)))]; cut=lambda d:d[(d.la>=-15)&(d.la<35)]
print('1. pull on (attack less launch), direction and bat speed held; launch -15 to 35'); X=['off','ad','b']; NM=['law','direction','bat']
m=cut(S[0][1]); m=m[m.tl.notna()]; q=np.percentile(m.tl,[33.3,66.7])
for lo,hi,t in ((0,q[0],'flat'),(q[0],q[1],'middle'),(q[1],90,'steep')): k=m[(m.tl>=lo)&(m.tl<hi)]; show('MLB %s, tan %.2f'%(t,np.tan(np.radians(k.tl.mean()))),k,X,names=NM); print('      years',fit(k,X)[2][:,0].round(3))
for t,d in S:
    d=cut(d); show(t+', all',d,X,names=NM); z=np.percentile(d.z,[33.3,66.7])
    for lo,hi,n in ((-9,z[0],'low'),(z[0],z[1],'middle'),(z[1],9,'high')): k=d[(d.z>=lo)&(d.z<hi)]; show('%s, %s pitches%s'%(t,n,', tan %.2f'%np.tan(np.radians(k.tl.mean())) if 'tl' in k else ''),k,X,names=NM)
    for lo,hi in ((-15,5),(5,35)): show('%s, launch %d to %d'%(t,lo,hi),d[(d.la>=lo)&(d.la<hi)],X,names=NM)
    for lo,hi in ((-30,0),(0,15),(15,40)): show('%s, attack less launch %d to %d'%(t,lo,hi),d[(d.off>=lo)&(d.off<hi)],X,names=NM)
print('\n2. bat speed and pitch speed, direction, law and place across held'); X=['b','v','ad','off','ins']; NM=['bat','pitch','direction','law','inside ft']
for t,d in S:
    d=cut(d); show(t+', pooled',d,X,names=NM); show(t+', inside hitters',inside(d,X+['p']),X,names=NM)
    h=d.groupby(['y','who','R'])[X+['p']].agg('mean'); h['n']=d.groupby(['y','who','R']).size(); h=h[h.n>=100].reset_index(); w=np.sqrt(h.n.values)
    f=lambda h:(lambda w:np.linalg.lstsq(np.column_stack([np.ones(len(h))]+[h[c] for c in X])*w[:,None],h.p.values*w,rcond=None)[0][1:])(np.sqrt(h.n.values)); b=f(h); r=np.random.default_rng(1); e=np.std([f(h.sample(len(h),replace=True,random_state=int(r.integers(1e9)))) for _ in range(200)],axis=0)
    print('  %-30s n %6d '%(t+", hitters' means",len(h))+' | '.join('%s %+.3f (%.3f)'%z for z in zip(NM,b,e)),'| sd of hitters: bat %.2f, ball to pull %.2f'%(h.b.std(),h.p.std()))
    d['b0']=d.b; show(t+', bat speed alone, pooled',d,['b0']); show(t+', alone, inside',inside(d,['b0','p']),['b0'])
    for lo,hi in ((4,10),(-10,0),(10,25)): k=d[(d.la>=lo)&(d.la<hi)&(d.ins.abs()<=.25)]; show('%s, 660 cut, launch %d to %d'%(t,lo,hi),k,X[:4],names=NM); show('   the same inside hitters',inside(k,X[:4]+['p']),X[:4],names=NM)
print("\n3. the bat's direction by depth, inside hitters")
for t,d in S:
    k=d[(d.mph>=91)&(d.ins.abs()<=.35)]; show(t+', 91 up, middle',inside(k,['ad','dep']),['dep'],y='ad'); show(t+', all',inside(d,['ad','dep']),['dep'],y='ad'); k=cut(d); k=k[k.la<10]; show(t+', ball by bat, launch under 10',k,['ad','off','b'])
    if t=='ours': show('ours, the older place (depth)',inside(d[(d.mph>=91)&(d.ins.abs()<=.35)],['ad','dep0']),['dep0'],y='ad')
