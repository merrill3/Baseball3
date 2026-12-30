# The architect, after 675: MLB's infield hits by the runner's own time to first (Savant's home-to-first seconds, by batter-season). Counts only.
# Low balls (launch under 10, no bunt, Coors out) first touched by an infielder. Of 100: hits; errors.
import csv,glob,collections
H={}
for y in (2024,2025,2026):
    for r in csv.DictReader(open('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig')):
        try: H[(str(y),r['player_id'])]=float(r['hp_to_1b'])
        except: pass
B=[(0,4.15),(4.15,4.25),(4.25,4.35),(4.35,4.45),(4.45,4.55),(4.55,4.65),(4.65,4.8),(4.8,9)]
C=collections.defaultdict(lambda:[0,0,0]); no=0
for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
    for r in csv.DictReader(open(f,encoding='utf-8-sig')):
        try: la=float(r['launch_angle']); ev=float(r['launch_speed']); loc=int(float(r['hit_location']))
        except: continue
        if la>=10 or loc>=7 or 'bunt' in (r.get('des') or '').lower() or r.get('home_team')=='COL': continue
        t=H.get((r['game_year'],r['batter']))
        if t is None: no+=1; continue
        e=r.get('events') or ''; k=1 if e in ('single','double','triple') else (2 if e=='field_error' else 0)
        b=[i for i,(a,z) in enumerate(B) if a<=t<z][0]
        kind='chop' if la<-15 else 'not'; hard='hard' if ev>=85 else 'soft'
        for key in ((hard,kind,b),('man',loc,hard,kind,b),(hard,kind,r['stand'],b)): C[key][k]+=1
print('balls without a home-to-first time, left out:',no)
def line(name,key):
    out=[]
    for b in range(len(B)):
        c=C.get(key+(b,),[0,0,0]); n=sum(c); out.append('%5.1f'%(100*c[1]/n) if n>=150 else '    .')
    ns=[sum(C.get(key+(b,),[0,0,0])) for b in range(len(B))]
    print('  %-26s %s   (balls %s)'%(name,' '.join(out),' '.join(str(x) for x in ns)))
print('hits of 100 by the batter\'s home-to-first seconds: under 4.15, then tenths to 4.65, 4.65 to 4.8, over 4.8')
for h in ('hard','soft'):
    for k in ('not','chop'): line('%s, %s'%(h,'a chop' if k=='chop' else 'not a chop'),(h,k))
for s in 'LR': line('hard, not a chop, bats %s'%s,('hard','not',s))
for s in 'LR': line('soft chop, bats %s'%s,('soft','chop',s))
for p,nm in ((1,'pitcher'),(3,'first'),(4,'second'),(5,'third'),(6,'short')):
    line('%s: hard, not a chop'%nm,('man',p,'hard','not'))
for p,nm in ((5,'third'),(6,'short'),(4,'second')): line('%s: soft chop'%nm,('man',p,'soft','chop'))
