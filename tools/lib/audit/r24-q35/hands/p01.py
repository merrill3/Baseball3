import sys; sys.path.insert(0,"/tmp/claude-0/s/436410762147/scratchpad/v35/hands")
from lib import *
a,d=load(); print('fair, no bunts, no COL home, hit place known:',len(a),'| tracked',len(d),'| untracked of 100: %.1f'%(100*(1-a.trk.mean())),'by year',T([100*(1-g.trk.mean()) for _,g in a.groupby('y')],'%.1f'))
print('fair low tracked depth pct 10 30 50 70 90:',T(np.percentile(low(d).dep,[10,30,50,70,90]),'%.1f'),'(cuts used',CUT,')')
# P0 selection
a['side']=pd.cut(a.ins,[-9,-.283,.283,9],labels=['out','mid','in']); a['evc']=pd.cut(a.ev,[0,65,75,85,95,130],right=False)
print('P0 untracked of 100 by pitch side (fixed thirds +/-.283 ft; n):',' | '.join('%s %.1f (%d)'%(k,100*(1-g.trk.mean()),len(g)) for k,g in a.groupby('side',observed=True)))
print('P0 untracked of 100 by exit speed class:',' | '.join('%s %.1f (%d)'%(k,100*(1-g.trk.mean()),len(g)) for k,g in a.groupby('evc',observed=True)),'| ev missing n',int(a.ev.isna().sum()))
for nm,g in (('low',a[a.la<10]),('10-25',a[(a.la>=10)&(a.la<25)])): print('P0 untracked,',nm,'by side:',' '.join('%s %.1f'%(k,100*(1-x.trk.mean())) for k,x in g.groupby('side',observed=True)))
# P1 table 4
Q={'low speeds held':'+1.3 -1.2 -1.2 0 -5.0 -26.5','low +turn held':'+0.1 -2.9 -2.4 0 -2.9 -16.1','10-25 +turn held':'-3.1 -5.3 -3.3 0 -0.1 -22.1'}
for nm,q,t in (('low speeds held',low(d),False),('low +turn held',low(d),True),('10-25 +turn held',mid(d),True)):
    b,s=bands6(q,'h',t); print('\nP1',nm,'| n by band',list(np.bincount(q.b,minlength=6)),'\n   mine ',T(b),'\n   err  ',T(s,'%.1f'),'\n   quest',Q[nm])
    for k,g in q.groupby('y'): b,s=bands6(g,'h',t); print('   %d  '%k,T(b),'| err',T(s,'%.1f'))
    for k,g in q.groupby('R'): b,s=bands6(g,'h',t); print('   %s  '%('RHB ' if k else 'LHB '),T(b),'| err',T(s,'%.1f'),'n',len(g))
    b,s=bands6(q,'lost',t); print('   speed lost x100',T(100*b,'%+.2f'),'| err',T(100*s,'%.2f'))
# bootstrap check of the sandwich, low +turn held
q=low(d); ids=q.who.unique(); rng=np.random.default_rng(1); gi={k:v.values for k,v in q.groupby('who').indices.items()} if False else q.groupby('who').indices; R=[]
for i in range(60):
    pick=rng.choice(ids,len(ids)); idx=np.concatenate([gi[k] for k in pick]); g=q.iloc[idx].copy(); g['who']=np.repeat(np.arange(len(pick)),[len(gi[k]) for k in pick]); R.append(bands6(g,'h',True)[0])
print('\nP1 batter bootstrap (60 draws) errors, low +turn held:',T(np.std(R,0,ddof=1),'%.1f'),'| batters',len(ids))
# ix sign
print('\nintercept_x present on tracked: %.3f'%d.ix.notna().mean()); x=d[d.ix.notna()]
for k,g in x.groupby('R'): print('  %s ix mean %.1f sd %.1f pct 1/10/50/90/99 %s | share below 0: %.4f | slope on plate_x RAW (catcher view) %+.2f in/ft | on ins %+.2f in/ft r=%.2f | on depth %+.3f in/in'%('RHB' if k else 'LHB',g.ix.mean(),g.ix.std(),T(np.percentile(g.ix,[1,10,50,90,99]),'%.1f'),(g.ix<0).mean(),np.polyfit(g.ins*(-1 if k else 1),g.ix,1)[0],np.polyfit(g.ins,g.ix,1)[0],np.corrcoef(g.ins,g.ix)[0,1],np.polyfit(g.dep,g.ix,1)[0]))
