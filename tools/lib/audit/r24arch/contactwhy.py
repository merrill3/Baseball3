# Reads contactwhy.js: what ten points change in the results, and what the first different pitch turned into (state.md 517d).   python3 contactwhy.py DIR
import json,sys,numpy as np
D=sys.argv[1]; HIT={'1B','2B','3B','HR'}; NOAB={'BB','HBP','SF','CI',None}
def load(k): return json.load(open(f'{D}/{k}.json'))
def tab(d):
    r=[x[0] for x in d['rows']]; n=len(r); c=lambda s:sum(x in s for x in r); ab=n-c(NOAB); h=c(HIT); hr=c({'HR'}); k=c({'K'})
    X=[p for x in d['rows'] for p in x[2] if p[0]=='X' and p[2] is not None]; ev=np.array([p[2] for p in X]); la=np.array([p[3] for p in X]); C=d['counts']
    return dict(runs=d['value']*d['pa'],AVG=1000*h/ab,K=100*k/n,BB=100*c({'BB'})/n,HR=100*hr/n,BABIP=1000*(h-hr)/(ab-k-hr),H_con=1000*h/(ab-k),whiff=100*C['whiff']/C['sw'],foul=100*C['foul']/C['sw'],inplay=100*C['bip']/C['sw'],EV=ev.mean(),hard=100*(ev>=95).mean(),weak=100*(ev<70).mean(),LA=la.mean(),low=100*(la<-10).mean(),line=100*((la>=8)&(la<=32)).mean(),pop=100*(la>50).mean(),pit=C['pitches']/n)
B=load('contact-50'); b=tab(B); print('%-14s'%'at 50',' '.join('%s %.2f |'%(k,v) for k,v in b.items()))
for k in ('contact-30','contact-40','contact-60','contact-70','contact-80','rawPower-60','vision-60','barrel-60','launch-60','discipline-60'):
    t=tab(load(k)); print('%-14s'%k,' '.join('%s %+.2f |'%(q,t[q]-b[q]) for q in t))
T=load('contact-60'); import collections; tr=collections.Counter(); val=collections.defaultdict(list); ex=collections.defaultdict(list); cnt=collections.Counter()
for x,y in zip(B['rows'],T['rows']):
    for p,q in zip(x[2],y[2]):
        if p!=q:
            a=p[0]+'>'+q[0]; tr[a]+=1; val[a].append((y[1]-x[1])); ex[a].append((p[2],p[3],q[2],q[3],y[0] in HIT,x[0] in HIT,q[1])); break
N=len(B['rows']); print('\nthe first pitch that differs, 50 > 60, per 1,000 plate appearances: how many, runs each, runs in all')
for a,n in tr.most_common(14):
    e=ex[a]; m=lambda i:np.mean([z[i] for z in e if z[i] is not None]) if any(z[i] is not None for z in e) else float('nan'); print('  %-5s %6.1f  %+.3f  %+.2f | before EV %.1f LA %.1f hits %.3f | after EV %.1f LA %.1f hits %.3f'%(a,1000*n/N,np.mean(val[a]),1000*sum(val[a])/N,m(0),m(1),np.mean([z[5] for z in e]),m(2),m(3),np.mean([z[4] for z in e])))
