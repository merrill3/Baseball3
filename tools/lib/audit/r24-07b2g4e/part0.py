# 7b2g4e (749) part 0: the proof.   python3 -I -B -W ignore part0.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib749 import *
d,o,a=load(); bips(a,d); m=mlb(); print('MLB fair with Colorado out, tracked: %d; fouls %d'%(d.fair.sum(),(~d.fair).sum()),'| ours, high parks out: fair %d, fouls %d'%(o.fair.sum(),(~o.fair).sum()))
for n,q in (('MLB',d),('joined3',o)):
    f=q[q.fair&(q.la<10)]; t=table(f.evw.values if 'evw' in f else f.ev.values,(f.lostw if 'evw' in f else f.lost).values,f.b.values,f.y.values); print('fair, under 10, hard share (error) and lost by band: %-8s'%n,' | '.join('%.1f (%.1f) %.3f'%(x[0],x[1],x[2]) for x in t))
L=[json.load(open(O+'joined3-%d.json'%s)) for s in SEEDS]; print('joined3 a game, by the log: fouls',T([c['r']['F']/c['games'] for c in L]),'in play',T([c['r']['X']/c['games'] for c in L]),'| touched balls in all',len(a),'| fair terciles of side: MLB',np.percentile(d.ins[d.fair],[100/3,200/3]).round(3),'ours',np.percentile(o.ins[o.fair],[100/3,200/3]).round(3))
f=fouls(); f=f[~f.high]; b=m[~m.high]; print('MLB balls lacking something: fouls %.1f of 100, of them with a depth %.1f; in play %.1f'%(100*f[F].isna().any(axis=1).mean(),100*f[f[F].isna().any(axis=1)].dep.notna().mean(),100*b[F].isna().any(axis=1).mean()))
for n,q in (('MLB',d),('ours',o)): print(n,'balls by side',[int((q.side==s).sum()) for s in range(3)],'inside 12 to 48 of 100: %.1f'%(100*q.k.between(0,11).mean()),'| mean depth by side',T([q.dep[q.side==s].mean() for s in range(3)]),'| mean feet inside',T([q.ins[q.side==s].mean() for s in range(3)],'%.2f'))
print('737c\'s counts, Colorado out, tracked or not: fair %d, fouls %d'%(len(b),len(f))) # wanted: 356,391 and 372,109
c=cuts(d); print('737\'s own cuts, unrounded',T(c,'%.3f'))
for n,q in (('MLB',d),('joined3',o)):
    q=q[q.fair&(q.la<10)]; t=table((q.evw if 'evw' in q else q.ev).values,(q.lostw if 'evw' in q else q.lost).values,np.digitize(q.dep,c),q.y.values); print('  on them: %-8s'%n,T([x[0] for x in t]))
