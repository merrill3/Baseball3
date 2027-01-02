# 7b2g4g (752) part 1: who lacks a bat speed; the whole shares; the miss share by cuts.   python3 -I -B -W ignore part1.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib752 import *
import lib752
m,o=both(); print('thirds of all swings (MLB): side',lib752.SI.round(3),'height',lib752.HT.round(2))
print('\nMLB swings lacking a bat speed, and lacking it or under 50 mph, of 100:'); 
for n,i in (('missed, plain',(m.res==0)&~m.tip&~m.blocked),('missed, blocked',m.blocked),('foul tip',m.tip),('foul',m.res==1),('in play',m.res==2)): print('  %-16s n %7d  lacking %.1f | lacking or under 50: %.1f | by year'%(n,i.sum(),100*m.bs[i].isna().mean(),100*(~(m.bs[i]>=50)).mean()),T([100*(~(m.bs[i&(m.y==y)]>=50)).mean() for y in (2024,2025,2026)]))
print('ours under 50 of 100: missed %.1f foul %.1f fair %.1f'%tuple(100*(o.bs[o.res==j]<50).mean() for j in range(3)))
print('\nof 100 swings: missed, foul, fair (error); a game')
for n,q in (('MLB, every swing',m),('MLB, foul tips as fouls',m.assign(res=np.where(m.tip,1,m.res))),('MLB, tracked 50 up',m[m.bs>=50]),('ours, every swing',o),('ours, 50 up',o[o.bs>=50])):
    print('  %-26s'%n,' | '.join('%.1f (%.1f)'%sh(100.*(q.res==j),q) for j in range(3)),'| a game',T([(q.res==j).sum()/q.groupby('y').game.nunique().sum() for j in range(3)]))
M,U=prep(m),prep(o)
for nm,a,b in (('EVERY swing, tracked or not',cuts752(m.copy()),cuts752(o.copy())),('tracked, 50 up, as in the steps',M,U)):
    print('\nmiss share by cut,',nm,': MLB | ours | ours less MLB | share of swings MLB, ours')
    L=[(KN[j],lambda q,j=j:q.kind==j) for j in range(3)]+[(VN[j],lambda q,j=j:q.v==j) for j in range(6)]+[(n,lambda q,j=j:q.sd==j) for j,n in enumerate(('outside','middle','inside'))]+[(n,lambda q,j=j:q.ht==j) for j,n in enumerate(('low','mid height','high'))]+[('no strikes',lambda q:q.st==0),('one strike',lambda q:q.st==1),('two strikes',lambda q:q.st==2)]
    for n,f in L:
        x,y=a[f(a)],b[f(b)]; p,r=sh(100.*(x.res==0),x),sh(100.*(y.res==0),y); print('  %-14s %5.1f (%.1f) | %5.1f (%.1f) | %+5.1f (%.1f) | %4.1f %4.1f'%(n,*p,*r,r[0]-p[0],np.hypot(p[1],r[1]),100*len(x)/len(a),100*len(y)/len(b)))
print('\nours: misses for timing past 80 ms alone, of 100 misses',T([100*o.bytime[(o.res==0)&(o.kind==k)].mean() for k in range(3)]),'by kind')
print('foul tips of 100 of MLB\'s misses: %.1f'%(100*m.tip[m.res==0].mean()))
