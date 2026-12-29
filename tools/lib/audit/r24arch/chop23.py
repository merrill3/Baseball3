# tests of outside answer 23 on MLB's batted balls. Prints counts only, never a play's words.
import csv,glob,math,collections
import numpy as np
sp={}
for y in (2024,2025,2026):
    try:
        for r in csv.DictReader(open('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig')):
            try: sp[(str(y),r['player_id'])]=float(r['sprint_speed'])
            except: pass
    except FileNotFoundError: pass
R=[]
for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
    for r in csv.DictReader(open(f,encoding='utf-8-sig')):
        try: la=float(r['launch_angle']); ev=float(r['launch_speed']); x=float(r['hc_x']); y=float(r['hc_y'])
        except: continue
        if la>-30 or not(30<=ev<95) or 'bunt' in (r.get('des') or '').lower() or r.get('home_team')=='COL': continue
        ang=math.degrees(math.atan2(x-125.42,198.27-y)); d=2.5*math.hypot(x-125.42,198.27-y)
        R.append(dict(ev=ev,la=la,ang=ang,d=d,loc=r.get('hit_location') or '',pt=r.get('p_throws'),st=r.get('stand'),hit=r.get('events') in('single','double','triple','home_run'),err=r.get('events')=='field_error',
                      b3=bool(r.get('on_3b')),b1=bool(r.get('on_1b')),b2=bool(r.get('on_2b')),s=sp.get((r['game_date'][:4],r['batter']))))
print('chops',len(R),'years in files',len(set(1 for _ in [0])))
def pc(v,ps=(10,50,90)): return ' '.join('%.0f'%p for p in np.percentile(v,ps)) if len(v)>4 else '-'
print('\nT1. The mound: chops at 30 to 60 mph, by the pitcher\'s hand and the side the ball went (third side = more than 10 deg toward third)')
for side,f in (('third side',lambda a:a<-10),('middle',lambda a:-10<=a<=10),('first side',lambda a:a>10)):
    for pt in 'RL':
        v=[r for r in R if r['ev']<60 and r['pt']==pt and f(r['ang'])]; n=len(v)
        if not n: continue
        sh=lambda k:100*sum(r['loc']==k for r in v)/n; P=[r for r in v if r['loc']=='1']
        print('  %-10s %sHP: n %5d | pitcher %4.1f catcher %4.1f first %4.1f third %4.1f | hits of 100 when the pitcher has it %4.1f (n %d) | all hits %4.1f'%(side,pt,n,sh('1'),sh('2'),sh('3'),sh('5'),100*sum(r['hit'] for r in P)/max(1,len(P)),len(P),100*sum(r['hit'] for r in v)/n))
print('\nT2. Third base on chops at 30 to 60 mph he has: where picked up (10 50 90, ft) and his share of third-side chops')
S=[r['s'] for r in R if r['s']]; q=np.percentile(S,[25,50,75])
def grp(name,f):
    v=[r for r in R if r['ev']<60 and f(r)]; t=[r for r in v if r['loc']=='5']; side=[r for r in v if r['ang']<-10]
    print('  %-26s n %4d picked up %-11s hits of 100 %4.1f | of third-side chops (%d) third has %4.1f, pitcher %4.1f, catcher %4.1f'%(name,len(t),pc([r['d'] for r in t]),100*sum(r['hit'] for r in t)/max(1,len(t)),len(side),100*sum(r['loc']=='5' for r in side)/max(1,len(side)),100*sum(r['loc']=='1' for r in side)/max(1,len(side)),100*sum(r['loc']=='2' for r in side)/max(1,len(side))))
grp('batter slowest quarter',lambda r:r['s'] and r['s']<q[0]); grp('second quarter',lambda r:r['s'] and q[0]<=r['s']<q[1]); grp('third quarter',lambda r:r['s'] and q[1]<=r['s']<q[2]); grp('fastest quarter',lambda r:r['s'] and r['s']>=q[2])
grp('bases empty',lambda r:not(r['b1'] or r['b2'] or r['b3'])); grp('man on third',lambda r:r['b3']); grp('man on first, third open',lambda r:r['b1'] and not r['b3'])
grp('right-handed batter',lambda r:r['st']=='R'); grp('left-handed batter',lambda r:r['st']=='L')
print('\nT3. Errors on chops under 70 mph by the batter\'s speed third: of 100 chops, hits and errors')
t=np.percentile(S,[33.3,66.7])
for name,f in (('slow',lambda s:s<t[0]),('middle',lambda s:t[0]<=s<t[1]),('fast',lambda s:s>=t[1])):
    v=[r for r in R if r['ev']<70 and r['s'] and f(r['s'])]; print('  %-7s n %5d hits %4.1f errors %4.1f'%(name,len(v),100*sum(r['hit'] for r in v)/len(v),100*sum(r['err'] for r in v)/len(v)))
print('\nT4. How far the batter\'s speed moves hits, by who has it, chops under 70 mph: spread of time is what the answer says sets it. Hits of 100 by speed third')
for k,nm in (('1','pitcher'),('2','catcher'),('3','first'),('5','third'),('46','second, short')):
    row=[]
    for f in (lambda s:s<t[0],lambda s:t[0]<=s<t[1],lambda s:s>=t[1]):
        v=[r for r in R if r['ev']<70 and r['s'] and f(r['s']) and r['loc'] and r['loc'] in k]; row.append('%4.1f (%d)'%(100*sum(r['hit'] for r in v)/max(1,len(v)),len(v)))
    print('  %-14s'%nm,'  '.join(row))
print('\nT5. Second check: is third\'s wide spread the ball or where he stands? Bases empty, chops he has: picked up (10 50 90) by exit speed and by how steep')
for lo,hi in ((30,40),(40,50),(50,60),(60,70),(70,95)):
    v=[r['d'] for r in R if lo<=r['ev']<hi and r['loc']=='5' and not(r['b1'] or r['b2'] or r['b3'])]; print('  %d to %d mph: n %4d  %s'%(lo,hi,len(v),pc(v)))
v=[r for r in R if r['ev']<60 and r['loc']=='5' and not(r['b1'] or r['b2'] or r['b3'])]
d=np.array([r['d'] for r in v]); X=np.column_stack([np.ones(len(v)),[r['ev'] for r in v],[r['la'] for r in v],[abs(r['ang']) for r in v]]); b=np.linalg.lstsq(X,d,rcond=None)[0]; e=d-X@b
print('  30 to 60 mph, bases empty: spread of pickup %.1f ft; left after exit speed, steepness and direction %.1f ft (per mph %+.2f, per deg of launch %+.2f)'%(d.std(),e.std(),b[1],b[2]))
print('\nT6. T1 again by the batter\'s side: the pitcher\'s share, and hits of 100 on all such chops')
for side,f in (('third side',lambda a:a<-10),('first side',lambda a:a>10)):
    for st_ in 'RL':
        row=[]
        for pt in 'RL':
            v=[r for r in R if r['ev']<60 and r['pt']==pt and r['st']==st_ and f(r['ang'])]; n=len(v)
            row.append('%sHP n %4d pitcher has %4.1f, hits %4.1f'%(pt,n,100*sum(r['loc']=='1' for r in v)/max(1,n),100*sum(r['hit'] for r in v)/max(1,n)))
        print('  %-10s %s-handed batter: %s'%(side,st_,' | '.join(row)))
