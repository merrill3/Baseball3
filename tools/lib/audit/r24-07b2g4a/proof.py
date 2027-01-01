# 7b2g4a (728): proof: balls in play a game, ours beside MLB's; readings present; the spread of each reading.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib728 import *
m=mlb(); o=ours()
for t,d in (('MLB',m),('ours',o)): print('%-4s balls in play a game (bunts out, fouls out): %s'%(t,' '.join('%d: %.2f (%d games)'%(y,len(q)/q.game.nunique(),q.game.nunique()) for y,q in d.groupby('y'))))
print('MLB, readings present by year:',{int(y):round(float(q[['ad','aa','bs','tl','dep']].notna().all(axis=1).mean()),3) for y,q in m.groupby('y')}); print('ours, hitters a season',[q.who.nunique() for _,q in o.groupby('y')],'direction present %.3f'%o.ad.notna().mean())
for c,n in (('ad','direction'),('aa','attack angle'),('bs','bat speed'),('dep','depth'),('mph','pitch speed'),('la','launch'),('ev','exit speed'),('p','ball to pull')):
    print('  %-13s'%n+' | '.join('%s 10 50 90: %6.1f %6.1f %6.1f sd %5.1f'%((t,)+tuple(np.nanpercentile(d[c],[10,50,90]))+(d[c].std(),)) for t,d in (('MLB',m),('ours',o))))
