# The architect's test of outside answer 27 on MLB's batted balls (Savant, kept outside the repository). Counts only.
# Low ball: launch under 10 degrees, no bunt, Coors left out. First touched by an infielder (hit_location 1 to 6; 1 is the pitcher).
# Of 100 such balls: hits (single, double, triple), errors (field_error), the two together. Runner's speed: Savant's sprint speed, ft/s.
import csv,glob,collections
SP={}
for y in (2024,2025,2026):
    for r in csv.DictReader(open('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig')):
        try: SP[(str(y),r['player_id'])]=float(r['sprint_speed'])
        except: pass
def spd(v): return 'slow' if v<=26.0 else ('fast' if v>=28.5 else 'mid')
def lab(la): return 'chop' if la<-15 else ('down' if la<-5 else ('flat' if la<5 else 'liner'))
def evb(ev): return 'u75' if ev<75 else ('75' if ev<85 else ('85' if ev<95 else ('95' if ev<105 else '105')))
C=collections.defaultdict(lambda:[0,0,0]); n=0; nosp=0
for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
    for r in csv.DictReader(open(f,encoding='utf-8-sig')):
        try: la=float(r['launch_angle']); ev=float(r['launch_speed']); loc=int(float(r['hit_location']))
        except: continue
        if la>=10 or 'bunt' in (r.get('des') or '').lower() or r.get('home_team')=='COL': continue
        n+=1
        if loc>=7: continue
        e=r.get('events') or ''; k=1 if e in ('single','double','triple') else (2 if e=='field_error' else 0)
        v=SP.get((r['game_year'],r['batter']))
        if v is None: nosp+=1
        s=spd(v) if v is not None else 'none'; L=lab(la); E=evb(ev); hard='hard' if ev>=85 else 'soft'
        for key in (('all',),('ev',E),('la',hard,L),('la-sp',hard,L,s),('ev-sp',E,s),('flat-ev-sp',E,s) if L in('flat','down','liner') else None,
                    ('pos',loc),('pos-hard-notchop',loc) if hard=='hard' and L!='chop' else None,('pos-hard-notchop-slow',loc) if hard=='hard' and L!='chop' and s=='slow' else None,
                    ('pos-soft',loc) if hard=='soft' else None,('pos-la',loc,hard,L)):
            if key: C[key][k]+=1
def row(name,key):
    c=C.get(key)
    if not c or sum(c)<30: print('  %-34s too few (%d)'%(name,sum(c) if c else 0)); return
    t=sum(c); print('  %-34s %6d balls | hits %5.1f | errors %4.1f | no out %5.1f | hits of 1,000 low balls %5.2f'%(name,t,100*c[1]/t,100*c[2]/t,100*(c[1]+c[2])/t,1000*c[1]/n))
print('low balls',n,'; first touched by an infielder',sum(C[('all',)]),'; without a sprint speed',nosp); row('all',('all',))
print('BY EXIT SPEED'); [row(e,('ev',e)) for e in ('u75','75','85','95','105')]
print('PUSHBACK 1: 85 mph and up by launch (chop under -15; down -15 to -5; flat -5 to 5; liner 5 to 10)'); [row('hard '+l,('la','hard',l)) for l in ('chop','down','flat','liner')]
print('  and under 85 mph'); [row('soft '+l,('la','soft',l)) for l in ('chop','down','flat','liner')]
print('THE CHECK: 85 mph and up, by launch and runner (slow 26.0 or less; fast 28.5 or more)')
for l in ('chop','down','flat','liner'):
    for s in ('slow','mid','fast'): row('hard %s, %s'%(l,s),('la-sp','hard',l,s))
print('NOT A CHOP, by exit speed and runner: the floor (slow) and the race (fast less slow)')
for e in ('u75','75','85','95','105'):
    for s in ('slow','mid','fast'): row('%s, %s'%(e,s),('flat-ev-sp',e,s))
print('BY THE MAN (1 pitcher, 2 catcher, 3 first, 4 second, 5 third, 6 short)')
for p in range(1,7): row('man %d, all'%p,('pos',p)); row('man %d, under 85'%p,('pos-soft',p)); row('man %d, 85 up, not a chop'%p,('pos-hard-notchop',p)); row('man %d, 85 up, not a chop, slow runner'%p,('pos-hard-notchop-slow',p))
print('THIRD AND SHORT by launch, 85 mph and up, then under 85')
for p in (5,6,4,3):
    for h in ('hard','soft'):
        for l in ('chop','down','flat','liner'): row('man %d %s %s'%(p,h,l),('pos-la',p,h,l))
