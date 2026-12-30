# The architect, ruling 686: MLB's men caught of 100 by feet to go at the catch, all tries against tries the catcher threw on, and how often he held the ball.
# Tries of second from the catchers' lists (delayed steals out; ordinary tries: no handed start). Counts only; no names, no rows.
import json,glob,statistics as st,math
T={}
for f in sorted(glob.glob('/root/w/svc/*.json')):
    for r in json.load(open(f))['data']:
        if r.get('target_base')!='2B' or r.get('r_primary_lead') in (None,'') or r.get('is_sba_delayed'): continue
        T[r['play_id']]=r
A=list(T.values()); fl=lambda r,c: float(r[c]) if r.get(c) not in (None,'') else None
m=st.mean(fl(r,'r_primary_lead') for r in A)
O=[r for r in A if fl(r,'r_primary_lead')-m<6 and fl(r,'distance_to_target') is not None]
dm=st.mean(fl(r,'distance_to_target') for r in O)
print('ordinary tries %d; mean feet to go at the catch %.2f; caught %.1f of 100; held %.1f of 100'%(len(O),dm,100*sum(1 for r in O if r['is_runner_cs'])/len(O),100*sum(1 for r in O if r.get('is_throw_held'))/len(O)))
print('feet from the mean | tries | caught of 100, all (error) | held of 100 | caught of 100 thrown on (error) | caught among held')
for c in (-6,-4,-2,0,2,4,6):
    R=[r for r in O if c-1<=fl(r,'distance_to_target')-dm<c+1]; n=len(R)
    if not n: continue
    p=sum(1 for r in R if r['is_runner_cs'])/n; H=[r for r in R if r.get('is_throw_held')]; Th=[r for r in R if not r.get('is_throw_held')]
    q=sum(1 for r in Th if r['is_runner_cs'])/max(1,len(Th))
    print('  %+d | %5d | %5.1f (%.1f) | %5.1f | %5.1f (%.1f) | %d of %d'%(c,n,100*p,100*math.sqrt(p*(1-p)/n),100*len(H)/n,100*q,100*math.sqrt(q*(1-q)/max(1,len(Th))),sum(1 for r in H if r['is_runner_cs']),len(H)))
# does a hold go with a slow exchange or with where the runner is? pop time listed on holds?
for name,R in (('thrown on',[r for r in O if not r.get('is_throw_held')]),('held',[r for r in O if r.get('is_throw_held')])):
    for c in ('pop_time','pos2_f_exchange','distance_to_target','r_primary_lead'):
        v=[fl(r,c) for r in R if fl(r,c) is not None]
        if v: print('  %s, %s: mean %.2f, sd %.2f [%d of %d]'%(name,c,st.mean(v),st.pstdev(v),len(v),len(R)))
