# The architect's test of outside answer 25 (the infield's reach by distance). MLB 2024-2026, launch angle under 10, bunts out, Denver out.
# Prints counts and shares only. "Through" = the first man to touch the ball is an outfielder.
import csv,glob,re,json,math,collections
def pages():
    S={}
    for p in '3456':
        for s in 'RL':
            for c in ('0','1','27'):
                n=0;tx=0;ty=0
                for f in glob.glob('/root/w/pos/p-*-%s-%s-*.json'%(s,c)):
                    for z in json.load(open(f))['positionData']:
                        if z['pos_id']==p:
                            m=int(z['n']); n+=m; tx+=m*float(z['avg_norm_start_pos_x']); ty+=m*float(z['avg_norm_start_pos_y'])
                S[p,s,c]=(tx/n,ty/n)
    return S
P=pages()
seen={}
for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
    with open(f,encoding='utf-8-sig',newline='') as g:
        for r in csv.DictReader(g):
            if r.get('events'): seen[(r['game_pk'],r['at_bat_number'])]=r
B=[]
for r in seen.values():
    try: la=float(r['launch_angle']); ev=float(r['launch_speed']); hx=float(r['hc_x']); hy=float(r['hc_y'])
    except: continue
    if la>=10 or r.get('home_team')=='COL': continue
    des=r.get('des') or ''
    if ' bunt' in des.lower() or not r.get('hit_location'): continue
    hl=int(r['hit_location']); e=r['events']
    m=re.match(r'^(.*?)(?:, deflected by|\. )',des)
    defl='deflected by' in des and m and re.search(r'\bto (?:left|center|right) fielder',m.group(1))
    thru=1 if (hl>=7 or defl) else 0
    hit=e in('single','double','triple','home_run')
    out=0 if (thru or hit or e=='field_error') else 1
    x=2.5*(hx-125.42); y=2.5*(198.27-hy)
    if y<=0: continue
    th=math.atan2(x,y)
    st=r['stand']; c='0' if not(r['on_1b'] or r['on_2b'] or r['on_3b']) else ('1' if (r['on_1b'] and not r['on_2b'] and not r['on_3b']) else '27')
    best=None
    for p in '3456':
        sx,sy=P[p,st,c]; d=sx*math.cos(th)-sy*math.sin(th)   # + : the ball passes on the third-base side of the man
        if best is None or abs(d)<abs(best[0]): best=(d,p)
    try: px=float(r['plate_x'])
    except: px=None
    B.append(dict(d=best[0],p=best[1],la=la,ev=ev,thru=thru,out=out,st=st,c=c,al=r.get('if_fielding_alignment') or '?',bat=r['batter'],th=math.degrees(th),px=px,pt=r.get('pitch_type') or '',inn=int(r['inning'])))
print('balls',len(B),' through of 1,000: %.0f'%(1000*sum(b['thru'] for b in B)/len(B)))
BIN=((0,3),(3,6),(6,10),(10,15),(15,99)); BN=('0-3','3-6','6-10','10-15','15+')
def row(nm,S,what='thru'):
    o=[]
    for lo,hi in BIN:
        z=[b for b in S if lo<=abs(b['d'])<hi]
        o.append('%5.1f (%5d)'%(100*sum(b[what] for b in z)/len(z),len(z)) if len(z)>=40 else '    . (%5d)'%len(z))
    print('  %-46s'%nm,' '.join(o))
print('\n## 1. Through of 100, by feet from the nearest man\'s usual spot (0-3, 3-6, 6-10, 10-15, 15+); balls in brackets')
row('all',B); row('all: OUTS of 100',B,'out')
print('\n## 2. By launch angle (answer 25: low liners go over him)')
for lo,hi in ((-90,-5),(-5,0),(0,3),(3,5),(5,8),(8,10)): row('launch %d to %d'%(lo,hi),[b for b in B if lo<=b['la']<hi])
print('  -- under 3 degrees only, by exit speed')
for lo,hi in ((0,75),(75,85),(85,95),(95,105),(105,130)): row('la<3, %d to %d mph'%(lo,hi),[b for b in B if b['la']<3 and lo<=b['ev']<hi])
print('  -- 5 to 10 degrees, by exit speed')
for lo,hi in ((0,85),(85,95),(95,105),(105,130)): row('la 5-10, %d to %d mph'%(lo,hi),[b for b in B if b['la']>=5 and lo<=b['ev']<hi])
print('\n## 3. By the club\'s alignment on that pitch (Savant\'s if_fielding_alignment)')
ca=collections.Counter(b['al'] for b in B); print('  counts',dict(ca))
for a in ca:
    if ca[a]>2000: row(a,[b for b in B if b['al']==a]); row(a+', la<3',[b for b in B if b['al']==a and b['la']<3])
for st in 'RL':
    for a in ca:
        if ca[a]>2000: row('batter %s, %s'%(st,a),[b for b in B if b['al']==a and b['st']==st])
print('\n## 4. Straight-up hitters: own mean direction on these balls within 2 degrees of the side\'s (60 balls or more)')
by=collections.defaultdict(list)
for b in B: by[b['bat'],b['st']].append(b['th'])
mean={s:sum(b['th'] for b in B if b['st']==s)/sum(1 for b in B if b['st']==s) for s in 'RL'}
sd={}
import statistics
for s in 'RL':
    ms=[sum(v)/len(v) for (k,t),v in by.items() if t==s and len(v)>=60]; sd[s]=statistics.pstdev(ms); print('  side',s,'mean direction %.1f deg; hitters %d; spread of hitters\' means %.1f deg; 10/50/90 %.1f %.1f %.1f'%(mean[s],len(ms),sd[s],*[sorted(ms)[int(q*len(ms))] for q in (.1,.5,.9)]))
dev={k:(sum(v)/len(v)-mean[k[1]]) for k,v in by.items() if len(v)>=60}
for b in B: b['dev']=dev.get((b['bat'],b['st']))
Q=[b for b in B if b['dev'] is not None]
row('all with 60+',Q)
row('straight-up (within 2 deg)',[b for b in Q if abs(b['dev'])<2])
row('2 to 5 deg off',[b for b in Q if 2<=abs(b['dev'])<5])
row('5 deg or more off',[b for b in Q if abs(b['dev'])>=5])
N=[b for b in Q if abs(b['dev'])<2 and b['c']=='0' and b['al']=='Standard' and b['inn']<=7]
row('straight-up, nobody on, Standard, inn 1-7',N)
row('  the same, la<3',[b for b in N if b['la']<3])
row('  the same, la<3, 90-98 mph',[b for b in N if b['la']<3 and 90<=b['ev']<98])
N2=[b for b in B if b['c']=='0' and b['al']=='Standard' and b['la']<3]
row('ALL hitters, nobody on, Standard, la<3',N2)
print('  -- finer bins, nobody on, Standard, la<3, by exit speed: through of 100 at 0-2,2-4,4-6,6-8,8-10,10-12,12-14,14-17,17-20,20-25,25+ ft')
FB=(0,2,4,6,8,10,12,14,17,20,25,99)
for lo,hi in ((60,80),(80,90),(90,98),(98,130)):
    z=[b for b in N2 if lo<=b['ev']<hi]; o=[]
    for i in range(len(FB)-1):
        w=[b for b in z if FB[i]<=abs(b['d'])<FB[i+1]]; o.append('%3.0f'%(100*sum(b['thru'] for b in w)/len(w)) if len(w)>=40 else '  .')
    print('  %3d-%3d mph (n %5d)'%(lo,hi,len(z)),' '.join(o))
print('  -- the same by the man nearest (all speeds 80-98)')
for p,nm in (('3','first'),('4','second'),('6','short'),('5','third')):
    z=[b for b in N2 if b['p']==p and 80<=b['ev']<98]; o=[]
    for i in range(len(FB)-1):
        w=[b for b in z if FB[i]<=abs(b['d'])<FB[i+1]]; o.append('%3.0f'%(100*sum(b['thru'] for b in w)/len(w)) if len(w)>=40 else '  .')
    print('  %-6s (n %5d)'%(nm,len(z)),' '.join(o))
print('\n## 5. The side the ball passes him on (second, short, third; + is his right, the backhand of a right-handed thrower): nobody on, Standard, la<3, 80-98 mph; through of 100')
for p,nm in (('4','second'),('6','short'),('5','third')):
    for sg,sn in ((1,'to his right (third-base side)'),(-1,'to his left (first-base side)')):
        row(nm+' '+sn,[b for b in N2 if b['p']==p and 80<=b['ev']<98 and b['d']*sg>0])
print('\n## 6. With the pitch or against it: la<5, 85-100 mph, nobody on, Standard. Inside third / outside third of pitches by plate_x for the batter\'s side; the ball passes the man on the pull side or the other side')
Z=[b for b in B if b['c']=='0' and b['al']=='Standard' and b['la']<5 and 85<=b['ev']<100 and b['px'] is not None]
for b in Z:
    ins=-b['px'] if b['st']=='R' else b['px']      # + = inside
    b['loc']='in' if ins>0.28 else ('out' if ins<-0.28 else 'mid')
    pull=b['d']>0 if b['st']=='R' else b['d']<0     # ball passes on the batter's pull side of the man
    b['side']='pull' if pull else 'oppo'
    b['fast']=b['pt'] in('FF','SI','FC')
for loc in ('in','mid','out'):
    for sd_ in ('pull','oppo'): row('pitch %s, ball to the man\'s %s side'%(loc,sd_),[b for b in Z if b['loc']==loc and b['side']==sd_])
for f,fn in ((True,'fastballs'),(False,'the rest')):
    for sd_ in ('pull','oppo'): row('%s, ball to the man\'s %s side'%(fn,sd_),[b for b in Z if b['fast']==f and b['side']==sd_])
print('\n## 7. Do clubs stand where THIS hitter hits it? Each man\'s usual spot turned by f x (the hitter\'s own mean direction less the side\'s); la<3, 80 mph up, hitters with 60+. Through of 100 by feet; the steepest row is the truest spot')
for st in 'RL':
    Z=[b for b in Q if b['st']==st and b['la']<3 and b['ev']>=80]
    for f in (-.5,0,.25,.5,.75,1.0):
        S=[]
        for b in Z:
            th=math.radians(b['th']-f*b['dev']); best=None
            for p in '3456':
                sx,sy=P[p,st,b['c']]; d=sx*math.cos(th)-sy*math.sin(th)
                if best is None or abs(d)<abs(best): best=d
            S.append(dict(d=best,thru=b['thru']))
        near=[s for s in S if abs(s['d'])<6]; far=[s for s in S if abs(s['d'])>=15]
        row('batter %s, f %.2f'%(st,f),S); print('      near (under 6 ft) %.1f, far (15 up) %.1f, far less near %.1f'%(100*sum(s['thru'] for s in near)/len(near),100*sum(s['thru'] for s in far)/len(far),100*sum(s['thru'] for s in far)/len(far)-100*sum(s['thru'] for s in near)/len(near)))
print('\n## 8. Left-handed batters, la<3, 80 up: the same by alignment (is the side\'s average spot a mix of two set-ups?)')
for a in ('Standard','Infield shade'):
    row('L, '+a,[b for b in B if b['st']=='L' and b['al']==a and b['la']<3 and b['ev']>=80])
    for p,nm in (('3','first'),('4','second'),('6','short'),('5','third')):
        z=[b for b in B if b['st']=='L' and b['al']==a and b['la']<3 and b['ev']>=80 and b['p']==p]
        print('      nearest %s: balls %d, mean signed feet %+.1f, through %.1f'%(nm,len(z),sum(b['d'] for b in z)/len(z),100*sum(b['thru'] for b in z)/len(z)))
print('  share of balls by direction (tens of degrees, -45 to 45), L batters la<3 80 up: Standard, then shade; then through of 100 in each')
for a in ('Standard','Infield shade'):
    z=[b for b in B if b['st']=='L' and b['al']==a and b['la']<3 and b['ev']>=80]
    print('   %-14s'%a,' '.join('%4.1f'%(100*sum(1 for b in z if lo<=b['th']<lo+10)/len(z)) for lo in range(-45,45,10)),'|',' '.join('%3.0f'%(100*sum(b['thru'] for b in z if lo<=b['th']<lo+10)/max(1,sum(1 for b in z if lo<=b['th']<lo+10))) for lo in range(-45,45,10)))
