# my check of 658's "habit": how runners differ in tries of second beyond speed, from Savant's own basestealing table. Counts and fits only.
import csv,math,sys
import numpy as np
def load(y):
    sp={r['player_id']:float(r['sprint_speed']) for r in csv.DictReader(open('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig')) if r.get('sprint_speed')}
    out={}
    for r in csv.DictReader(open('/tmp/claude-0/s/436410762147/scratchpad/sv2/bs%d.csv'%y,encoding='utf-8-sig')):
        n=int(float(r['n_init'])); t=int(float(r['n_sb']))+int(float(r['n_cs'])); cs=int(float(r['n_cs']))
        try: l1=float(r['r_primary_lead']); l2=float(r['r_secondary_lead'])
        except: l1=l2=float('nan')
        if r['player_id'] in sp: out[r['player_id']]=(n,t,cs,sp[r['player_id']],l1,l2)
    return out
res={}
for y in (2024,2025):
    d=load(y); v=np.array([x for x in d.values() if x[0]>=150]); n,t,cs,s,l1,l2=v.T
    rate=100*t/n; print(y,'runners with 150 chances or more',len(v),'| chances',int(n.sum()),'tries',int(t.sum()),'of 100: %.2f'%(100*t.sum()/n.sum()),'| out of 100 tries %.1f'%(100*cs.sum()/t.sum()))
    print('   tries of 100, 10 50 90: %.1f %.1f %.1f'%tuple(np.percentile(rate,[10,50,90])))
    z=np.log((t+.5)/(n-t+.5)); w=1/(1/(t+.5)+1/(n-t+.5)); X=np.column_stack([np.ones(len(v)),s-27,(s-27)**2]); W=np.diag(w)
    b=np.linalg.solve(X.T@W@X,X.T@W@z); e=z-X@b
    tot=np.average((z-np.average(z,weights=w))**2,weights=w); left=np.average(e**2,weights=w); samp=np.average(1/w,weights=w)
    print('   log odds: per ft/s %.2f | spread in all %.2f, left after speed %.2f, of which chance %.2f, so beyond speed and chance %.2f'%(b[1],math.sqrt(tot),math.sqrt(left),math.sqrt(samp),math.sqrt(max(0,left-samp))))
    ok=~np.isnan(l1); X2=np.column_stack([np.ones(ok.sum()),s[ok]-27,l1[ok]-l1[ok].mean()]); b2=np.linalg.lstsq(X2*np.sqrt(w[ok])[:,None],e[ok]*np.sqrt(w[ok]),rcond=None)[0]
    print('   the first lead, ft, 10 50 90: %.1f %.1f %.1f; what is left after speed, per ft of lead: %+.2f log odds; r of lead with speed %.2f, with what is left %.2f'%(*np.percentile(l1[ok],[10,50,90]),b2[2],np.corrcoef(l1[ok],s[ok])[0,1],np.corrcoef(l1[ok],e[ok])[0,1]))
    res[y]={k:ee for k,ee in zip([k for k,x in d.items() if x[0]>=150],e)}
k=[i for i in res[2024] if i in res[2025]]; a=np.array([res[2024][i] for i in k]); b=np.array([res[2025][i] for i in k])
print('year to year, what is left after speed: r %.2f over %d runners'%(np.corrcoef(a,b)[0,1],len(k)))
