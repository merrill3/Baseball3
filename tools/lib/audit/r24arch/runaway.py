# The architect's reading after 674: what MLB's runaway starts are. Savant's lists of tries of second by catcher-season (fetched by
# r24-07b2u3/fetch661.sh and r24-07b2u11/fetch673.sh into /root/w, outside the repository) joined to the pitch files for the base state. Counts only.
import json,glob,gzip,csv,collections,math,statistics as st
T={}
for f in sorted(glob.glob('/root/w/svc/*.json')):
    for r in json.load(open(f))['data']:
        if r.get('target_base')!='2B' or r.get('r_primary_lead') in (None,'') or not r.get('is_game_regular',1): continue
        T[r['play_id']]=r
T=list(T.values()); num=lambda v:float(v) if v not in (None,'') else None
for r in T: r['T2']=float(r['r_primary_lead']); r['d']=num(r.get('distance_to_target')); r['out']=1 if r.get('is_runner_cs') else 0
nd=sum(1 for r in T if r.get('is_sba_delayed')); A=[r for r in T if not r.get('is_sba_delayed')]
print('tries of second listed with feet off the base at release: %d; delayed steals %d left out; read %d'%(len(T),nd,len(A)))
m=st.mean(r['T2'] for r in A); print('feet off the base at release: mean %.2f, sd %.2f'%(m,st.pstdev(r['T2'] for r in A)))
for r in A: r['x']=r['T2']-m; r['run']=r['x']>=10
R=[r for r in A if r['run']]; N=[r for r in A if not r['run']]
pc=lambda a,b:100*a/b if b else float('nan')
print('RUNAWAYS (10 ft or more past the mean at release): %d, %.2f of 100; caught %d; off right-handers %.0f of 100 (all tries %.0f)'%(len(R),pc(len(R),len(A)),sum(r['out'] for r in R),pc(sum(r['pitch_hand']=='R' for r in R),len(R)),pc(sum(r['pitch_hand']=='R' for r in A),len(A))))
print('THE TAIL, feet past the mean at release: tries, caught of 100, no throw of 100')
for a in range(-8,26,2):
    q=[r for r in A if a<=r['x']<a+2]
    if q: print('  %+3d to %+3d  %5d  %5.1f  %5.1f'%(a,a+2,len(q),pc(sum(r['out'] for r in q),len(q)),pc(sum(1 for r in q if r.get('is_throw_held')),len(q))))
def split(name,key,order=None):
    c=collections.Counter(key(r) for r in A); cr=collections.Counter(key(r) for r in R)
    print(name+': tries of 100 | runaways of 100 runaways | runaways of 100 tries in the group')
    for k in (order or sorted(c,key=lambda z:str(z))):
        if c[k]>=40: print('  %-22s %5.1f | %5.1f | %5.2f   (%d tries)'%(str(k),pc(c[k],len(A)),pc(cr[k],len(R)),pc(cr[k],c[k]),c[k]))
split('BY YEAR',lambda r:r.get('year'))
split('BY THE PITCHER\'S HAND',lambda r:r.get('pitch_hand'))
split('BY PICKOFF TRIES OR STEP-OFFS ALREADY USED ON THIS BATTER (the list\'s own count)',lambda r:min(int(r.get('N_prior_pickoffs_with_reset') or 0),3))
split('PITCHOUT',lambda r:r.get('is_pitchout'))
split('THE CATCHER HELD THE BALL',lambda r:r.get('is_throw_held'))
split('THROW TYPE',lambda r:r.get('throw_type'))
# the base state and outs, from the pitch files (the at-bat's first pitch)
S={}
for f in sorted(glob.glob('/root/b3-audit/ruled/pitches-*.tsv.gz')):
    with gzip.open(f,'rt') as h:
        for p in csv.DictReader(h,delimiter='\t'):
            k=(p['game_pk'],p['at_bat_number'])
            if k not in S or int(p['pitch_number'])<S[k][0]: S[k]=(int(p['pitch_number']),p['on_2b'] not in ('','NA','nan'),p['on_3b'] not in ('','NA','nan'),p['outs_when_up'],p['inning'])
j=0
for r in A:
    s=S.get((str(r['game_pk']),str(r['at_bat_number'])))
    r['s']=s; j+=s is not None
print('joined to an at-bat: %d of %d'%(j,len(A)))
B=[r for r in A if r['s']]; A0,R0=A,R; A=B; R=[r for r in B if r['run']]
split('A MAN ON THIRD AS THE AT-BAT BEGAN',lambda r:r['s'][2])
split('A MAN ON SECOND AS THE AT-BAT BEGAN (a double steal)',lambda r:r['s'][1])
split('OUTS',lambda r:r['s'][3])
split('INNING',lambda r:min(int(r['s'][4]),10))
A,R=A0,R0
sp=lambda q:[float(r['seasonal_sprint_speed']) for r in q if r.get('seasonal_sprint_speed') not in (None,'')]
qs=lambda v:' '.join('%.1f'%sorted(v)[int(p*(len(v)-1))] for p in (.1,.25,.5,.75,.9))
print('RUNNER\'S SPRINT SPEED 10 25 50 75 90: runaways %s | the rest %s'%(qs(sp(R)),qs(sp(N))))
# do they repeat? observed spread of runaways per pitcher (and runner, catcher) against chance at the hand's own rate
import random
random.seed(674)
def repeat(name,key,byhand=True):
    rate={h:pc(sum(1 for r in R if r['pitch_hand']==h),sum(1 for r in A if r['pitch_hand']==h))/100 for h in 'LR'}
    g=collections.defaultdict(list)
    for r in A: g[key(r)].append(r)
    obs=[sum(r['run'] for r in v) for v in g.values()]
    stat=lambda o:(sum(1 for x in o if x>=2),sum(1 for x in o if x>=3),max(o),sum(1 for x in o if x>=1))
    sims=[stat([sum(random.random()<rate[r['pitch_hand']] for r in v) for v in g.values()]) for _ in range(300)]
    o=stat(obs); print('%s: %d of them; with 1 or more runaways %d (chance %.0f); 2 or more %d (chance %.1f, sd %.1f); 3 or more %d (chance %.1f); the most %d (chance %.1f)'%(name,len(g),o[3],st.mean(s[3] for s in sims),o[0],st.mean(s[0] for s in sims),st.pstdev(s[0] for s in sims),o[1],st.mean(s[1] for s in sims),o[2],st.mean(s[2] for s in sims)))
    top=sorted(obs,reverse=True); half=0; c=0
    for x in top:
        c+=x; half+=1
        if c>=len(R)/2: break
    print('     half of all runaways come off %d of them (tries against those: %.1f of 100 tries)'%(half,pc(sum(len(v) for v in sorted(g.values(),key=lambda v:-sum(r['run'] for r in v))[:half]),len(A))))
repeat('PITCHER-SEASONS',lambda r:(r['pitcher_id'],r['year'])); repeat('PITCHERS, three years',lambda r:r['pitcher_id'])
repeat('RUNNER-SEASONS',lambda r:(r['runner_id'],r['year'])); repeat('RUNNERS, three years',lambda r:r['runner_id']); repeat('CATCHER-SEASONS',lambda r:(r['catcher_id'],r['year']))
# the same pitcher next year: runaway rate against him in year y and y+1 (pitchers with 15 tries against in both)
g=collections.defaultdict(lambda:[0,0])
for r in A: g[(r['pitcher_id'],int(r['year']))][0]+=1; g[(r['pitcher_id'],int(r['year']))][1]+=r['run']
P=[(g[k][1]/g[k][0],g[(k[0],k[1]+1)][1]/g[(k[0],k[1]+1)][0]) for k in list(g) if g[k][0]>=15 and g.get((k[0],k[1]+1),[0])[0]>=15]
if len(P)>5:
    mx,my=st.mean(p[0] for p in P),st.mean(p[1] for p in P); r_=sum((a-mx)*(b-my) for a,b in P)/math.sqrt(sum((a-mx)**2 for a,b in P)*sum((b-my)**2 for a,b in P)); print('the same pitcher next year (15 tries against in both, %d pairs): r of the runaway share %.2f'%(len(P),r_))
# is a runaway a big lead or a big gain? the pitcher-season's mean feet at release on his other tries, runaways' pitchers against the rest
gm=collections.defaultdict(list)
for r in N: gm[(r['pitcher_id'],r['year'])].append(r['x'])
a=[st.mean(gm[(r['pitcher_id'],r['year'])]) for r in R if len(gm[(r['pitcher_id'],r['year'])])>=5]; b=[st.mean(v) for v in gm.values() if len(v)>=5]
print('the other tries against the runaways\' pitchers that season (5 or more): feet past the mean %.2f (%d runaways); all pitcher-seasons %.2f, sd %.2f'%(st.mean(a),len(a),st.mean(b),st.pstdev(b)))
