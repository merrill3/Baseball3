# Where MLB's infielders meet a ground ball they field (answer 25, question 5): feet from home of the place fielded, against the man's usual depth,
# by how far to the side he went and exit speed. Launch under 3 degrees, nobody on, bunts and Denver out, 2024-2026. Counts only.
import csv,glob,json,math,collections,statistics
P={}
for p in '456':
    for s in 'RL':
        n=0;tx=0;ty=0
        for f in glob.glob('/root/w/pos/p-*-%s-0-*.json'%s):
            for z in json.load(open(f))['positionData']:
                if z['pos_id']==p: m=int(z['n']); n+=m; tx+=m*float(z['avg_norm_start_pos_x']); ty+=m*float(z['avg_norm_start_pos_y'])
        P[p,s]=(tx/n,ty/n)
seen={}
for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
    with open(f,encoding='utf-8-sig',newline='') as g:
        for r in csv.DictReader(g):
            if r.get('events'): seen[(r['game_pk'],r['at_bat_number'])]=r
R=collections.defaultdict(list)
for r in seen.values():
    try: la=float(r['launch_angle']); ev=float(r['launch_speed']); hx=float(r['hc_x']); hy=float(r['hc_y'])
    except: continue
    if la>=3 or r.get('home_team')=='COL' or r['on_1b'] or r['on_2b'] or r['on_3b']: continue
    des=(r.get('des') or '').lower()
    if ' bunt' in des or r.get('hit_location') not in ('4','5','6') or r['events']!='field_out': continue
    p=r['hit_location']; x=2.5*(hx-125.42); y=2.5*(198.27-hy); sx,sy=P[p,r['stand']]
    th=math.atan2(x,y); side=abs(sx*math.cos(th)-sy*math.sin(th)); dep=math.hypot(x,y)-math.hypot(sx,sy)
    e='under 75' if ev<75 else ('75-85' if ev<85 else ('85-95' if ev<95 else '95 up'))
    s='0-5' if side<5 else ('5-10' if side<10 else ('10-15' if side<15 else ('15-20' if side<20 else '20+')))
    R[p,e,s].append(dep); R[p,'all','all'].append(dep); R[p,'usual',0]=[math.hypot(sx,sy)]
q=lambda v,f: sorted(v)[int(f*(len(v)-1))]
for p,nm in (('6','short'),('4','second'),('5','third')):
    print('\n## %s: usual depth %.0f ft (right-handed batter %.0f, left %.0f); outs fielded %d; feet deeper (+) or nearer home (-) than the usual depth: middle (10th, 90th) [balls]'%(nm,(math.hypot(*P[p,'R'])+math.hypot(*P[p,'L']))/2,math.hypot(*P[p,'R']),math.hypot(*P[p,'L']),len(R[p,'all','all'])))
    print('  all: %+.0f (%+.0f, %+.0f)'%(q(R[p,'all','all'],.5),q(R[p,'all','all'],.1),q(R[p,'all','all'],.9)))
    for e in ('under 75','75-85','85-95','95 up'):
        print('  %-9s'%e,' | '.join('%s ft: %+.0f (%+.0f, %+.0f) [%d]'%(s,q(R[p,e,s],.5),q(R[p,e,s],.1),q(R[p,e,s],.9),len(R[p,e,s])) if len(R[p,e,s])>=30 else '%s ft: .'%s for s in ('0-5','5-10','10-15','15-20','20+')))
