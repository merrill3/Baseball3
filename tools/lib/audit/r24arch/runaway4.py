# The architect, testing outside answer 28: how much spread between pitchers could the repeat test have seen? Handed starts (6 ft or more past the mean at release) by pitcher over three years,
# against chance at the hand's own rate, and against pitchers whose own rates differ (a gamma spread with the given sd over mean). Counts only.
import json,glob,collections,random,statistics as st
T={}
for f in sorted(glob.glob('/root/w/svc/*.json')):
    for r in json.load(open(f))['data']:
        if r.get('target_base')!='2B' or r.get('r_primary_lead') in (None,'') or r.get('is_sba_delayed'): continue
        T[r['play_id']]=r
A=list(T.values()); m=st.mean(float(r['r_primary_lead']) for r in A)
for r in A: r['g']=float(r['r_primary_lead'])-m>=6
rate={h:sum(r['g'] for r in A if r['pitch_hand']==h)/sum(1 for r in A if r['pitch_hand']==h) for h in 'LR'}
P=collections.defaultdict(lambda:[0,0,''])
for r in A: p=P[r['pitcher_id']]; p[0]+=1; p[1]+=r['g']; p[2]=r['pitch_hand']
P=list(P.values()); stat=lambda o:(sum(1 for x in o if x>=2),sum(1 for x in o if x>=3),sum(1 for x in o if x>=4),max(o))
obs=stat([p[1] for p in P]); print('pitchers %d, tries %d, handed starts %d (right %.2f, left %.2f of 100 tries)'%(len(P),len(A),sum(p[1] for p in P),100*rate['R'],100*rate['L']))
print('seen: pitchers with 2 or more %d, 3 or more %d, 4 or more %d, the most %d'%obs)
random.seed(28)
for cv in (0,.5,.75,1.0,1.5):
    S=[]
    for _ in range(300):
        o=[]
        for n,_,h in P:
            k=rate[h]*(random.gammavariate(1/cv**2,cv**2) if cv else 1); o.append(sum(random.random()<k for _ in range(n)))
        S.append(stat(o))
    print('pitchers differing by sd/mean %.2f: 2 or more %.1f (sd %.1f), 3 or more %.1f (sd %.1f), 4 or more %.1f (sd %.1f)'%(cv,st.mean(s[0] for s in S),st.pstdev(s[0] for s in S),st.mean(s[1] for s in S),st.pstdev(s[1] for s in S),st.mean(s[2] for s in S),st.pstdev(s[2] for s in S)))
