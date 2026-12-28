# 7b2g2a 1: MLB's own shape of the speed kept (share of the most the swing gives), fair balls: by side, height, kind, hand; 10 25 50 75 90, squared up (.8), between hitters. Beside it m9 on the bench of the same pitches.   python3 -W ignore shape.py [2026] [odd|even]
from g3 import *; M=real(); E=pd.read_pickle('/root/w/g2-bench%s.pkl'%YY[0]); w=[a for a in AR3 if a in('odd','even')]; A={'MLB':M,'m9':E}
if w: A={n:D[(M.game_pk.values if n=='MLB' else 0)%2==(w[0]=='odd')] if n=='MLB' else D for n,D in A.items()}
F={n:fair(D) for n,D in A.items()}; Q=[.1,.25,.5,.75,.9]; say=lambda x:T(x.kp.quantile(Q),'%.3f')+' | %.1f'%(100*(x.kp>=.8).mean())
for nm,c,ed in (('side, ft inside','ins',SD),('height','z',HT)):
    print('\n## by',nm); [print('  %+.1f to %+.1f '%(a,b)+' || '.join('%s %s (%d)'%(n,say(x[x[c].between(a,b)]),x[c].between(a,b).sum()) for n,x in F.items())) for a,b in zip(ed,ed[1:])]
print('\n## side within kind (fast, cutter, slow): squared up MLB, less; middle MLB, less')
for k in range(3): print('  ',k,' '.join('%.0f %+.0f; %.2f %+.3f |'%(100*(a.kp>=.8).mean(),100*((b.kp>=.8).mean()-(a.kp>=.8).mean()),a.kp.median(),b.kp.median()-a.kp.median()) for lo,hi in zip(SD,SD[1:]) for a,b in [[x[(CL(x.t)==k)&x.ins.between(lo,hi)] for x in F.values()]] if len(a)>100))
print('\n## side within height: squared up MLB, less')
for zl,zh in zip(HT,HT[1:]): print('   %.1f to %.1f '%(zl,zh),' '.join('%3.0f %+4.0f |'%(100*(a.kp>=.8).mean(),100*((b.kp>=.8).mean()-(a.kp>=.8).mean())) for lo,hi in zip(SD,SD[1:]) for a,b in [[x[x.z.between(zl,zh)&x.ins.between(lo,hi)] for x in F.values()]]))
print('\n## side within hand (RvR RvL LvL LvR)')
for p in range(4): print('  ',PR[p],' '.join('%3.0f %+4.0f |'%(100*(a.kp>=.8).mean(),100*((b.kp>=.8).mean()-(a.kp>=.8).mean())) for lo,hi in zip(SD,SD[1:]) for a,b in [[x[(x.pr==p)&x.ins.between(lo,hi)] for x in F.values()]]))
print('\n## fouls of 100 touched by side'); print('   ',' | '.join('%s %s'%(n,T([100*(D[(D.c>0)&D.ins.between(a,b)].c==1).mean() for a,b in zip(SD,SD[1:])],'%.1f')) for n,D in A.items()))
