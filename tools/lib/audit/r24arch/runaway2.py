# The architect, after runaway.py: the early break (12 ft or more past the mean at release) by the score, the runner's speed and outs. Counts only.
import json,glob,gzip,csv,collections,statistics as st,bisect
T={}
for f in sorted(glob.glob('/root/w/svc/*.json')):
    for r in json.load(open(f))['data']:
        if r.get('target_base')!='2B' or r.get('r_primary_lead') in (None,'') or r.get('is_sba_delayed'): continue
        T[r['play_id']]=r
A=list(T.values()); m=st.mean(float(r['r_primary_lead']) for r in A)
for r in A: r['x']=float(r['r_primary_lead'])-m; r['k']='break' if r['x']>=12 else ('tail' if r['x']>=6 else 'rest')
side={}
for f in sorted(glob.glob('/root/b3-audit/ruled/pitches-*.tsv.gz')):
    with gzip.open(f,'rt') as h:
        for p in csv.DictReader(h,delimiter='\t'): side[(p['game_pk'],p['at_bat_number'])]=(p['inning_topbot'],p['outs_when_up'],p['balls'],p['strikes'])
G=collections.defaultdict(list)
for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
    for r in csv.DictReader(open(f,encoding='utf-8-sig')):
        try: G[r['game_pk']].append((int(r['at_bat_number']),int(r['home_score']),int(r['away_score']),int(r['post_home_score']),int(r['post_away_score'])))
        except: pass
for g in G.values(): g.sort()
def lead(r):
    s=side.get((str(r['game_pk']),str(r['at_bat_number']))); g=G.get(str(r['game_pk']))
    if not s or not g: return None
    i=bisect.bisect_right(g,(int(r['at_bat_number']),99,99,99,99))-1
    if i<0: h,a=0,0
    else: e=g[i]; h,a=(e[1],e[2]) if e[0]==int(r['at_bat_number']) else (e[3],e[4])
    return (a-h) if s[0]=='Top' else (h-a)       # the runner's club ahead by
pc=lambda a,b:100*a/b if b else float('nan')
def table(name,key,order):
    c=collections.Counter((key(r),r['k']) for r in A if key(r) is not None); print(name+': tries | early breaks of 100 tries (12 ft+) | big jumps of 100 (6 to 12 ft)')
    for k in order:
        n=sum(c[(k,z)] for z in ('break','tail','rest'))
        if n>=40: print('  %-26s %5d | %5.2f | %5.2f'%(k,n,pc(c[(k,'break')],n),pc(c[(k,'tail')],n)))
print('tries %d; early breaks %d (%.2f of 100); big jumps %d (%.2f)'%(len(A),sum(r['k']=='break' for r in A),pc(sum(r['k']=='break' for r in A),len(A)),sum(r['k']=='tail' for r in A),pc(sum(r['k']=='tail' for r in A),len(A))))
def sc(r):
    d=lead(r)
    if d is None: return None
    return 'behind by 4 or more' if d<=-4 else ('behind by 1 to 3' if d<0 else ('tied' if d==0 else ('ahead by 1 to 3' if d<4 else 'ahead by 4 or more')))
table("THE RUNNER'S CLUB (score from the nearest ball in play before; rough)",sc,['behind by 4 or more','behind by 1 to 3','tied','ahead by 1 to 3','ahead by 4 or more'])
def spd(r):
    v=r.get('seasonal_sprint_speed')
    if v in (None,''): return None
    v=float(v); return 'under 27' if v<27 else ('27 to 28' if v<28 else ('28 to 29' if v<29 else '29 and up'))
table("THE RUNNER'S SPEED, ft/s",spd,['under 27','27 to 28','28 to 29','29 and up'])
table("THE RUNNER'S SPEED, right-handers only",lambda r:spd(r) if r['pitch_hand']=='R' else None,['under 27','27 to 28','28 to 29','29 and up'])
table('OUTS',lambda r:(side.get((str(r['game_pk']),str(r['at_bat_number']))) or [0,None])[1],['0','1','2'])
table('HAND',lambda r:r['pitch_hand'],['L','R'])
table('YEAR',lambda r:str(r['year']),['2024','2025','2026'])
B=[r for r in A if r['k']=='break']; d=[float(r['distance_to_target']) for r in B if r.get('distance_to_target') not in (None,'')]; x=sorted(r['x'] for r in B)
q=lambda v,p:sorted(v)[int(p*(len(v)-1))]
print('early breaks: feet past the mean at release 10th 50th 90th: %.1f %.1f %.1f; feet to go at the catch 10th 50th 90th: %.1f %.1f %.1f (all tries mean about 55.7); the catcher held the ball %.0f of 100'%(q(x,.1),q(x,.5),q(x,.9),q(d,.1),q(d,.5),q(d,.9),pc(sum(1 for r in B if r.get('is_throw_held')),len(B))))
C=[r for r in A if r['k']!='break']; xs=[r['x'] for r in C]; mm=st.mean(xs)
print('the rest without early breaks: sd %.2f; 5 10 25 50 75 90 95 past its own mean: %s'%(st.pstdev(xs),' '.join('%+.1f'%(q(xs,p)-mm) for p in (.05,.1,.25,.5,.75,.9,.95))))
h=[r for r in C if r.get('is_throw_held')]; print('the catcher held the ball on the rest: %.1f of 100; by feet past the mean: '%pc(len(h),len(C))+', '.join('%+d: %.0f'%(a,pc(sum(1 for r in C if a<=r['x']<a+2 and r.get('is_throw_held')),sum(1 for r in C if a<=r['x']<a+2))) for a in range(-6,12,2)))
