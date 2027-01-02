import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v755/turn')
from lib import *
m,o=load('mlb'),load('ours')
m['inz']=(m.zone.values>=1)&(m.zone.values<=9); o['inz']=(np.abs(o.ins.values)<=.83)&(o.z.values>=1.5)&(o.z.values<=3.5)
M,U=prep(own(m)),prep(own(o))
def row(tag,q,mix,extra=''):
    # ratio of spreads +4 over -4 on read balls; q standardized to mix's cells
    if len(q)<2000: print('  %-40s too few'%tag); return None
    t=tstats(q,wts(q,mix)[0]); a,b=t[2],t[6]
    if a is None or b is None: print('  %-40s too few at a step'%tag); return None
    r=dict(sd=b['sd']/a['sd'],p9010=(b['p'][4]-b['p'][0])/(a['p'][4]-a['p'][0]),iqr=(b['p'][3]-b['p'][1])/(a['p'][3]-a['p'][1]))
    print('  %-40s n %6d %6d | SD %.1f>%.1f ratio %.3f | 90-10 %3.0f>%3.0f %.3f | IQR %3.0f>%3.0f %.3f | past30 %.1f>%.1f (over+30 %.1f>%.1f, under-30 %.1f>%.1f) | mean %.1f>%.1f median %.0f>%.0f %s'%(
      tag,a['n'],b['n'],a['sd'],b['sd'],r['sd'],a['p'][4]-a['p'][0],b['p'][4]-b['p'][0],r['p9010'],a['p'][3]-a['p'][1],b['p'][3]-b['p'][1],r['iqr'],a['hi']+a['lo'],b['hi']+b['lo'],a['hi'],b['hi'],a['lo'],b['lo'],a['mean'],b['mean'],a['p'][2],b['p'][2],extra))
    return r,a,b
def sub(q,f): return q[f(q)].reset_index(drop=True)
print('=== 0. base'); row('MLB',M,M); row('ours',U,M)
print('\n=== 1. the tracker')
print(' a. noise added to OUR bat speed before the own mean and the step')
for sdn in (1.0,1.5,2.5):
    for seed in (1,2):
        q=prep(own(o,noise=sdn,seed=seed)); row('ours +%.1f mph noise, seed %d'%(sdn,seed),q,M)
print(' b. noise added to MLB bat speed (more noise should pull a real narrowing toward 1)')
for sdn in (1.0,1.5): q=prep(own(m,noise=sdn,seed=1)); row('MLB +%.1f mph noise'%sdn,q,M)
print(' c. parts of the turn, MLB and ours, read balls: SD at -8..+8 of launch alone, climb alone, corr(launch, climb)')
for n,q in (('MLB',M),('ours',U)):
    w=wts(q,M)[0]; r=q[np.isfinite(q.u.values)].reset_index(drop=True); wr=w[np.isfinite(q.u.values)]
    for col in ('la','aa','u'):
        t=tstats(r,wr,col); print('   %s %-3s SD by step'%(n,col),' '.join('%5.1f'%t[j]['sd'] for j in range(9)),'| +4/-4 %.3f | 90-10 ratio %.3f'%(t[6]['sd']/t[2]['sd'],(t[6]['p'][4]-t[6]['p'][0])/(t[2]['p'][4]-t[2]['p'][0])))
    cc=[]
    for j in range(9):
        k=r.s.values==j; z=wr[k]/wr[k].sum(); a=r.la.values[k]; b=r.aa.values[k]; ma,mb=(a*z).sum(),(b*z).sum(); cc.append((z*(a-ma)*(b-mb)).sum()/np.sqrt((z*(a-ma)**2).sum()*(z*(b-mb)**2).sum()))
    print('   %s corr(la,aa) by step'%n,' '.join('%5.2f'%v for v in cc))
print(' d. climb (attack angle) SD on MISSED swings by step of d (MLB only; no ball involved), inside kind x strikes, raw')
q=own(m); q=q[(q.res.values==0)&np.isfinite(q.aa.values)]; s=np.clip(np.round(q.d.values/2),-4,4).astype(int)+4
print('   n',' '.join('%6d'%(s==j).sum() for j in range(9))); print('   SD',' '.join('%6.1f'%q.aa.values[s==j].std() for j in range(9)))
print('   IQR',' '.join('%6.1f'%np.subtract(*np.percentile(q.aa.values[s==j],[75,25])) for j in range(9)))
print('\n=== 2. selection (each subset standardized to MLB\'s own mix of that subset)')
zt=np.percentile(M.z.values,[100/3,200/3]); print('  height thirds cut at %.2f, %.2f ft'%tuple(zt))
H=[('in zone',lambda q:q.inz.values),('out of zone',lambda q:~q.inz.values),('under two strikes',lambda q:q.st.values<2),('two strikes',lambda q:q.st.values>=2),
   ('0 strikes',lambda q:q.st.values==0),('1 strike',lambda q:q.st.values==1),
   ('low third',lambda q:q.z.values<zt[0]),('mid third',lambda q:(q.z.values>=zt[0])&(q.z.values<zt[1])),('high third',lambda q:q.z.values>=zt[1]),
   ('fastballs',lambda q:q.kind.values==0),('breaking',lambda q:q.kind.values==1),('off-speed',lambda q:q.kind.values==2),
   ('bat speed 60 up',lambda q:q.bs.values>=60),('bat speed 65 up',lambda q:q.bs.values>=65),
   ('in zone, <2 strikes, 60 up',lambda q:q.inz.values&(q.st.values<2)&(q.bs.values>=60)),
   ('in zone, <2 str, 60 up, fastballs',lambda q:q.inz.values&(q.st.values<2)&(q.bs.values>=60)&(q.kind.values==0)),
   ('in zone, <2 str, 60 up, FB, mid third',lambda q:q.inz.values&(q.st.values<2)&(q.bs.values>=60)&(q.kind.values==0)&(q.z.values>=zt[0])&(q.z.values<zt[1])),
   ('fair balls',lambda q:q.res.values==2),('fouls',lambda q:q.res.values==1)]
for t,f in H:
    a=sub(M,f); row('MLB '+t,a,a); row('ours '+t,sub(U,f),a)
print('  share of touched balls at -4 / +4 that are: (MLB, then ours; standardized)')
for n,q in (('MLB',M),('ours',U)):
    w=wts(q,M)[0]
    for t,y in (('two strikes',q.st.values>=2),('out of zone',~q.inz.values),('under 60 mph',q.bs.values<60),('low third',q.z.values<zt[0]),('high third',q.z.values>=zt[1])):
        s_=share(q,w,y); print('    %s %-14s %.1f / %.1f'%(n,t,s_[2],s_[6]))
print('\n=== 3. the unread fouls (MLB)')
rng=np.random.default_rng(11)
def filled(q,how):
    q=q.copy(); un=(q.res.values==1)&np.isnan(q.la.values); u=q.u.values.copy(); s=q.s.values
    for j in range(9):
        k=un&(s==j); rd=(s==j)&np.isfinite(q.u.values); ru=q.u.values[rd]; fl=(q.res.values==1)[rd]; la=q.la.values[rd]
        if how=='down': pool=ru[fl&(la<-20)]
        elif how=='up': pool=ru[fl&(la>=50)]
        elif how=='anyfoul': pool=ru[fl]
        elif how=='mean': pool=np.array([ru.mean()])
        elif how=='tails': pool=np.concatenate([ru[ru<=np.percentile(ru,5)],ru[ru>=np.percentile(ru,95)]])
        u[k]=rng.choice(pool,k.sum())
    q['u']=u; return q
for how in ('down','up','anyfoul','mean','tails'): row('unread as: '+how+' (same step)',filled(M,how),M)
def mixed(q,h2,h6):
    a,b=filled(q,h2),filled(q,h6); u=np.where(q.s.values<=4,a.u.values,b.u.values); x=q.copy(); x['u']=u; return x
row('BOUND up: mean at -4, 5/95 tails at +4',mixed(M,'mean','tails'),M); row('BOUND down: tails at -4, mean at +4',mixed(M,'tails','mean'),M)
row('mean at -4, beaten down at +4',mixed(M,'mean','down'),M); row('mean at -4, 50 up at +4',mixed(M,'mean','up'),M)
w=wts(M,M)[0]; un=(M.res.values==1)&np.isnan(M.la.values); print('  unread of 100 touched by step',' '.join('%.1f'%v for v in share(M,w,un)),'| unread with a climb reading %.3f'%np.isfinite(M.aa.values[un]).mean())
print('\n=== 4. depth: inside each 6-inch band (mix: MLB\'s cells of the band)')
E=[(-99,12),(12,18),(18,24),(24,30),(30,36),(36,42),(42,48),(48,999)]
for lo,hi in E:
    f=lambda q:(q.dep.values>=lo)&(q.dep.values<hi); a=sub(M,f); row('MLB depth %d to %d'%(lo,hi),a,a); row('ours depth %d to %d'%(lo,hi),sub(U,f),a)
