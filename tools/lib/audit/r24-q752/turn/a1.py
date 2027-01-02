import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v752/turn'); from common import *
m=mlb(); o=ours(); SI,HT=thirds(m); m=cuts(m,SI,HT); o=cuts(o,SI,HT)
m['oc']=np.where(m.res==0,np.where(m.tip,1,np.where(m.blocked,2,0)),m.res+2); ON=['miss plain','foul tip','miss blocked','foul','fair']
print('MLB: of 100 swings of each outcome: has bat speed | has swing length | bs<40 | 40-50 | 50-60 | >=60   (of tracked for the bs bins)')
for j,n in enumerate(ON):
    x=m[m.oc==j]; t=x.bs.notna(); b=x.bs[t]
    print('  %-13s n %7d  tracked %5.1f  sl %5.1f | of tracked: <40 %4.1f  40-50 %4.1f  50-60 %4.1f  60+ %5.1f'%(n,len(x),100*t.mean(),100*x.sl.notna().mean(),100*(b<40).mean(),100*((b>=40)&(b<50)).mean(),100*((b>=50)&(b<60)).mean(),100*(b>=60).mean()))
print('tracked share by outcome x kind x year')
for j,n in ((0,'miss(all)'),(1,'foul'),(2,'fair')):
    for k,kn in enumerate(('fast','break','off')):
        print('  %-9s %-5s'%(n,kn),' '.join('%d: %.1f (under50 of tracked %.1f)'%(y,100*m.bs[(m.res==j)&(m.kind==k)&(m.y==y)].notna().mean(),100*(m.bs[(m.res==j)&(m.kind==k)&(m.y==y)].dropna()<50).mean()) for y in (2024,2025,2026)))
print('tracked share by outcome x strikes:',[['%.1f'%(100*m.bs[(m.res==j)&(m.st==s)].notna().mean()) for s in range(3)] for j in range(3)])
print('tracked share by outcome x height third:',[['%.1f'%(100*m.bs[(m.res==j)&(m.ht==s)].notna().mean()) for s in range(3)] for j in range(3)])
print('under-50 share of tracked by outcome x height:',[['%.1f'%(100*(m.bs[(m.res==j)&(m.ht==s)].dropna()<50).mean()) for s in range(3)] for j in range(3)])
print('under-50 share of tracked by outcome x side:',[['%.1f'%(100*(m.bs[(m.res==j)&(m.sd==s)].dropna()<50).mean()) for s in range(3)] for j in range(3)])
print('under-50 share of tracked by outcome x strikes:',[['%.1f'%(100*(m.bs[(m.res==j)&(m.st==s)].dropna()<50).mean()) for s in range(3)] for j in range(3)])
print('ours under 50:',[ '%.2f'%(100*(o.bs[o.res==j]<50).mean()) for j in range(3)],'ours under 60:',[ '%.2f'%(100*(o.bs[o.res==j]<60).mean()) for j in range(3)],'MLB under 60 of tracked',[ '%.2f'%(100*(m.bs[m.res==j].dropna()<60).mean()) for j in range(3)])
# raw distributions: bat speed and swing length by outcome, by kind
def D(x): x=x.dropna().values; return '%6.2f %5.2f | %5.1f %5.1f %5.1f %5.1f %5.1f'%(x.mean(),x.std(),*np.percentile(x,[1,10,50,90,99])) if len(x)>30 else ''
print('\nraw bat speed (all tracked): mean sd | p1 p10 p50 p90 p99 ; then swing length same')
for k,kn in enumerate(('fast','break','off')):
    for j,n in enumerate(ON):
        x=m[(m.oc==j)&(m.kind==k)]; print('  MLB %-5s %-13s bs %s || sl %s'%(kn,n,D(x.bs),D(x.sl)))
    for j,n in enumerate(('missed','foul','fair')):
        x=o[(o.res==j)&(o.kind==k)]; print('  ours %-5s %-12s bs %s'%(kn,n,D(x.bs)))
# bs>=50 only
print('\nbs>=50 only: bat speed and swing length')
for k,kn in enumerate(('fast','break','off')):
    for j,n in enumerate(ON):
        x=m[(m.oc==j)&(m.kind==k)&(m.bs>=50)]; print('  MLB %-5s %-13s bs %s || sl %s'%(kn,n,D(x.bs),D(x.sl)))
    for j,n in enumerate(('missed','foul','fair')):
        x=o[(o.res==j)&(o.kind==k)&(o.bs>=50)]; print('  ours %-5s %-12s bs %s'%(kn,n,D(x.bs)))
# bat speed vs swing length relation by outcome (slope of bs on sl within unit), is miss measured at different point? 
print('\nswing length given bat speed band (bs within own mean +-1, tracked>=50), by outcome: mean sl, sd')
M=prep(m)
for k,kn in enumerate(('fast','break','off')):
    print(' ',kn,' | '.join('%s %.2f/%.2f'%(n,M.sl[(M.oc==j)&(M.kind==k)&(M.k.abs()<=1)].mean(),M.sl[(M.oc==j)&(M.kind==k)&(M.k.abs()<=1)].std()) for j,n in enumerate(ON)))
print('corr(bs, sl) by outcome, bs>=50:',[ '%.2f'%np.corrcoef(M.bs[(M.res==j)&M.sl.notna()],M.sl[(M.res==j)&M.sl.notna()])[0,1] for j in range(3)])
