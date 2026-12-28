# The outside answer on the infield near second base, tested: where MLB's infielders start by runners on (Savant's Situational Fielder Positioning, per fielder; fetched outside the repository).
# Usage: python3 -I spots556.py DIR      files pd-SEASON-POS-SIDE-FIRSTBASE-SHADED.json
import sys,json,glob,math,collections
D=collections.defaultdict(lambda:[0,0,0]); 
for f in glob.glob(sys.argv[1]+'/pd-*.json'):
    se,p,bs,fb,sh=f.split('/')[-1][3:-5].split('-')
    try: rows=json.load(open(f))['positionData']
    except Exception: continue
    for r in rows:
        n=float(r['n']); 
        for key in ((p,bs,fb,sh),(p,bs,fb,'all')):
            a=D[key]; a[0]+=n; a[1]+=n*r['avg_norm_start_pos_x']; a[2]+=n*r['avg_norm_start_pos_y']
N={'3':'first baseman','4':'second baseman','5':'third baseman','6':'shortstop'}; F={'0':'nobody on','1':'first only','27':'other runners'}
print('Where MLB\'s infielders start (2024, 2025; pitches-weighted mean of each fielder\'s mean): degrees from second base (+ toward first), feet from home; n in thousands')
for p in '4635':
    for bs in 'RL':
        print(' %s against %s-handers:'%(N[p],'right' if bs=='R' else 'left'))
        for sh,nm in (('all','all'),('0','not shaded'),('1','shaded')):
            o=[]
            for fb in ('0','1','27'):
                a=D.get((p,bs,fb,sh))
                if a and a[0]>0: x,y=a[1]/a[0],a[2]/a[0]; o.append('%s %+5.1f deg, %3.0f ft (%.0f)'%(F[fb],math.degrees(math.atan2(x,y)),math.hypot(x,y),a[0]/1000))
            print('    %-10s '%nm+' | '.join(o))
