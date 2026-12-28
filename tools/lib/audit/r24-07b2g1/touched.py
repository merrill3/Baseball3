# 7b2g1 part 1.1: all touched balls and fouls: the bat's direction, place in front and climb, 5 10 25 50 75 90 95, by kind; MLB's fouls with and without a launch read (without: 12 of 100).   python3 -W ignore touched.py Q.json [KEY]
from sim46 import *
m=pd.read_pickle('/root/w/m.pkl'); m=m[m.y<2026]; m=m.assign(front=m.intercept_ball_minus_batter_pos_y_inches,k=m.pitch_type.map(KM)); m=m[m.ad.notna()&m.aa.notna()&m.k.notna()&m.front.notna()&(m.ad.abs()<60)&(m.bat_speed>45)]
d=prep(ours('r2','104 105')); x=replay(d,json.load(open(sys.argv[1]))); Q=[.05,.1,.25,.5,.75,.9,.95]; f=lambda v:T(np.quantile(v,Q),'%6.1f') if len(v)>50 else ''
print('MLB: fair %.3f, foul with a launch %.3f, without %.3f | ours: fair %.3f, past a line %.3f, glanced %.3f'%(m.fair.mean(),(~m.fair&m.la.notna()).mean(),(~m.fair&m.la.isna()).mean(),x.fair.mean(),x.fo.mean(),(~x.kept).mean()))
for c in ('ad','front','aa'):
    for R in (True,False):
        for k in ('fast','slow'):
            a,b=[S(e,R) for e in (m,x)]; a,b=[e[(e.k<2) if k=='fast' else (e.k>2)] for e in (a,b)]
            print('%s %s %s all   MLB %s | told %s\n          fair  MLB %s | told %s\n          foul  MLB %s | told %s\n  low fouls     MLB %s | told, past a line %s\n  high fouls    MLB %s | told, past a line %s\n  no launch     MLB %s | told, glanced     %s'%(c,'RL'[not R],k,f(a[c]),f(b[c]),f(a[a.fair][c]),f(b[b.fair][c]),f(a[~a.fair][c]),f(b[~b.fair][c]),f(a[~a.fair&(a.la<10)][c]),f(b[b.fo&(b.la<10)][c]),f(a[~a.fair&(a.la>=10)][c]),f(b[b.fo&(b.la>=10)][c]),f(a[~a.fair&a.la.isna()][c]),f(b[~b.kept][c])))
