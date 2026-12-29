# The architect's test of outside answer 19 (the runner on third on a ground ball). MLB 2024-2026, launch under 10, bunts and Denver out. Counts only.
import csv,glob,re,collections
seen={}
for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
    with open(f,encoding='utf-8-sig',newline='') as g:
        for r in csv.DictReader(g):
            if r.get('events'): seen[(r['game_pk'],r['at_bat_number'])]=r
A=[];L=[]
for r in seen.values():
    try: la=float(r['launch_angle']); ev=float(r['launch_speed']); outs=int(r['outs_when_up']); runs=int(r['post_bat_score'])-int(r['bat_score'])
    except: continue
    des=(r.get('des') or '').lower()
    if la>=10 or r.get('home_team')=='COL' or ' bunt' in des or not r.get('hit_location') or outs>1 or not r['on_3b']: continue
    inf=int(r['hit_location'])<7
    d=dict(ev=ev,inf=inf,outs=outs,runs=runs,home='out at home' in des,y=r['game_date'][:4],e=r['events'])
    if not r['on_1b'] and not r['on_2b']: A.append(d)
    if r['on_1b'] and r['on_2b']: L.append(d)
EV=((0,75),(75,85),(85,95),(95,105),(105,130))
print('## 1. Runner on third only, fewer than two out: is "exit speed hardly matters" a sum of two things that cancel? (answer 19, part E)')
print('  balls %d; first touched by an infielder %d'%(len(A),sum(d['inf'] for d in A)))
for o in (0,1,'both'):
    print('  outs',o,'| by exit speed: balls, of 100 an infielder\'s; scores of 100: on all | on an infielder\'s | on balls through; out at home of 100 infielder\'s')
    for lo,hi in EV:
        z=[d for d in A if lo<=d['ev']<hi and (o=='both' or d['outs']==o)]; i=[d for d in z if d['inf']]; t=[d for d in z if not d['inf']]
        if len(i)<30: continue
        print('    %3d-%3d mph: %5d, %4.1f | %4.1f | %4.1f | %5.1f | %4.1f'%(lo,hi,len(z),100*len(i)/len(z),100*sum(d['runs']>0 for d in z)/len(z),100*sum(d['runs']>0 for d in i)/len(i),100*sum(d['runs']>0 for d in t)/max(1,len(t)),100*sum(d['home'] for d in i)/len(i)))
print('\n## 2. Bases loaded, fewer than two out, an infielder\'s ball: how many are there to read the force at home on? (answer 19, step 2)')
i=[d for d in L if d['inf']]
print('  balls %d; by season'%len(i),dict(collections.Counter(d['y'] for d in i)))
for o in (0,1):
    z=[d for d in i if d['outs']==o]
    print('  outs %d: balls %d; of 100: an out at home %.1f; no run scores %.1f; a double play %.1f; a hit %.1f'%(o,len(z),100*sum(d['home'] for d in z)/len(z),100*sum(d['runs']==0 for d in z)/len(z),100*sum('double_play' in d['e'] for d in z)/len(z),100*sum(d['e']=='single' for d in z)/len(z)))
    for lo,hi in EV:
        w=[d for d in z if lo<=d['ev']<hi]
        if len(w)>=30: print('      %3d-%3d mph: %4d, out at home %.1f, no run %.1f'%(lo,hi,len(w),100*sum(d['home'] for d in w)/len(w),100*sum(d['runs']==0 for d in w)/len(w)))
