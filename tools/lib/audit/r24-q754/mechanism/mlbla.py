import sys,numpy as np,pandas as pd
m=pd.read_pickle('/tmp/claude-0/s/436410762147/scratchpad/v752/turn/mlb.pkl')
q=m[m[['bs','ins','mph','z']].notna().all(axis=1)&(m.bs>=50)]
g=q.groupby('unit').bs; q=q.assign(d=q.bs-q.unit.map(g.mean()),nu=q.unit.map(g.size())); q=q[(q.nu>=50)&(q.d.abs()<=10)]; q['k']=np.round(q.d).astype(int)
h=q[(q.kind==0)&(q.ins.abs()<=.558)&q.z.between(1.83,3.17)&(q.st<2)]
print('MLB fastballs in the heart, under two strikes: swings',len(h),'fair',int((h.res==2).sum()),'foul',int((h.res==1).sum()),'fouls with a launch',int(((h.res==1)&h.la.notna()).sum()))
for lab,lo,hi in (('steps -6..-4',-6,-4),('steps -3..-1',-3,-1),('step 0',0,0),('steps +1..+3',1,3),('steps +4..+6',4,6)):
    s=h[(h.k>=lo)&(h.k<=hi)]; f=s[(s.res==2)&s.la.notna()]; o=s[(s.res==1)&s.la.notna()]; a=s[(s.res>0)&s.la.notna()]
    print('  %-13s fair launch p25 %.0f p50 %.0f p75 %.0f (n %d), share of fair under 0 deg %.1f, over 40 deg %.1f | read fouls launch p25 %.0f p50 %.0f p75 %.0f | all read contact p50 %.0f ; fair ev p50 %.1f p90 %.1f'%(lab,*np.percentile(f.la,[25,50,75]),len(f),100*(f.la<0).mean(),100*(f.la>40).mean(),*np.percentile(o.la,[25,50,75]),np.median(a.la),*np.nanpercentile(f.ev,[50,90])))
