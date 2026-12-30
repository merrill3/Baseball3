# The architect, ruling 676: why are MLB's runners caught less often off left-handers? Tries of second from the catchers' lists (first alone, delayed steals out).
# Read by the pitcher's hand: feet off first at release, feet to go at the catch, and men caught at the same feet to go. Counts only; no names, no rows.
import json,glob,collections,statistics as st,math,sys
T={}
for f in sorted(glob.glob('/root/w/svc/*.json')):
    for r in json.load(open(f))['data']:
        if r.get('target_base')!='2B' or r.get('r_primary_lead') in (None,'') or r.get('is_sba_delayed'): continue
        T[r['play_id']]=r
A=list(T.values())
if '--keys' in sys.argv: print(sorted(A[0].keys())); sys.exit()
fl=lambda r,c: float(r[c]) if r.get(c) not in (None,'') else None
m=st.mean(fl(r,'r_primary_lead') for r in A)
O=[r for r in A if fl(r,'r_primary_lead')-m<6]   # ordinary tries (no handed start)
def line(name,R):
    n=len(R); cs=sum(1 for r in R if r['is_runner_cs']); p=cs/n
    return '%s: tries %d, caught %.1f (%.1f) of 100'%(name,n,100*p,100*math.sqrt(p*(1-p)/n))
for h in 'RL':
    R=[r for r in A if r['pitch_hand']==h]; Q=[r for r in O if r['pitch_hand']==h]
    print(line('all tries, pitcher '+h,R)); print(line('ordinary tries, pitcher '+h,Q))
    for c in sys.argv[1:]:
        v=[fl(r,c) for r in Q if fl(r,c) is not None]
        if v: print('   %s: mean %.2f, sd %.2f, 10/50/90th %.2f %.2f %.2f [%d]'%(c,st.mean(v),st.pstdev(v),*[sorted(v)[int(len(v)*q)] for q in (.1,.5,.9)],len(v)))
# at the same feet to go at the catch
d=[fl(r,'distance_to_target') for r in O if fl(r,'distance_to_target') is not None]; dm=st.mean(d)
print('ordinary tries, men caught of 100 by feet to go at the catch from the mean (%.1f ft): right | left | left less right (error)'%dm)
tot=0;w=0
for lo,hi in ((-99,-3),(-3,-1),(-1,1),(1,3),(3,5),(5,99)):
    o=[]
    for h in 'RL':
        R=[r for r in O if r['pitch_hand']==h and fl(r,'distance_to_target') is not None and lo<=fl(r,'distance_to_target')-dm<hi]
        n=len(R); p=sum(1 for r in R if r['is_runner_cs'])/n; o.append((n,p))
    se=math.sqrt(sum(p*(1-p)/n for n,p in o)); df=o[1][1]-o[0][1]; tot+=df/se**2; w+=1/se**2
    print('   %4s to %4s ft: %5.1f [%d] | %5.1f [%d] | %+5.1f (%.1f)'%(lo,hi,100*o[0][1],o[0][0],100*o[1][1],o[1][0],100*df,100*se))
print('   pooled at the same feet to go: left less right %+.1f (%.1f)'%(100*tot/w,100/math.sqrt(w)))
# the catcher holding the ball, and by the batter's side if listed
for h in 'RL':
    Q=[r for r in O if r['pitch_hand']==h]
    if 'is_throw_held' in Q[0]: print('ordinary tries, pitcher %s: the catcher held the ball %.1f of 100'%(h,100*sum(1 for r in Q if r['is_throw_held'])/len(Q)))
