import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from my import *
m,info=mlb(); o=ours(); o=o[~o.high].reset_index(drop=True); m['cl']=m.who; o['cl']=o.y
ED=np.arange(12,49,3); SN=('outside','middle','inside')
def prep(q,FL):
    q=q[q[['bs','dep','ins','mph','z']].notna().all(axis=1)&(q.bs>=FL)].reset_index(drop=True); q['side']=np.digitize(q.ins,[-.304,.168]); q['k']=np.digitize(q.dep,ED)-1; u=pd.factorize(q.unit)[0]; n=np.bincount(u); q['own']=q.bs-(np.bincount(u,q.bs)/n)[u]; q['slow']=q.kind>0; q['nu']=n[u]; return q
out=open(os.path.dirname(os.path.abspath(__file__))+'/target_table.txt','w')
def P(*a):
    s=' '.join(str(x) for x in a); print(s); out.write(s+'\n')
for FL in (50,0):
    M,O=prep(m,FL),prep(o,FL)
    P('\n#### floor %g mph. Bat speed less the batter\'s own mean (batter on one side of the plate; ours: and season), touched balls, by 3-inch step of depth from 12 to 48. units with 50+ balls only: MLB %.1f of 100 balls, ours %.1f'%(FL,100*(M.nu>=50).mean(),100*(O.nu>=50).mean()))
    M,O=M[M.nu>=50],O[O.nu>=50]
    groups=[('ALL',lambda q:q.bs>-1)]+[(SN[s],lambda q,s=s:q.side==s) for s in range(3)]+([('fastballs',lambda q:~q.slow),('slow pitches',lambda q:q.slow)]+[('%s, %s'%(SN[s],kn),lambda q,s=s,sl=sl:(q.side==s)&(q.slow==sl)) for s in range(3) for kn,sl in (('fast',False),('slow',True))] if FL==50 else [])
    for nm,f in groups:
        P('== %s'%nm)
        for t,q,ml in (('MLB ',M[f(M)],True),('ours',O[f(O)],False)):
            G=[q[q.k==j] for j in range(12)]; me=[(cl_mean if ml else ys_mean)(g.own,g.cl) for g in G]
            P('  %s n    '%t,' '.join('%6d'%len(g) for g in G)); P('  %s mean '%t,' '.join('%+6.2f'%v[0] for v in me)); P('  %s err  '%t,' '.join('%6.2f'%v[1] for v in me)); P('  %s SD   '%t,' '.join('%6.2f'%g.own.std() for g in G)); P('  %s 10th '%t,' '.join('%+6.1f'%np.percentile(g.own,10) for g in G)); P('  %s 50th '%t,' '.join('%+6.1f'%np.percentile(g.own,50) for g in G)); P('  %s 90th '%t,' '.join('%+6.1f'%np.percentile(g.own,90) for g in G))
out.close()
