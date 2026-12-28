# 7b2g1m, the infield's row (583, 586a): where low balls (launch under 10) hit 85 mph up go, degrees, toward right field plus, and how far batters truly differ in it; as r24-07b2f6/balls.py reads them (the ball's own direction from the pitch files, no camera). MLB's numbers are that file's out/balls.txt and balls-2026.txt (infielders' marks put right, Denver out).   row(ARM,SEEDS,YEARS), from read.py; alone: SEEDS=".." python3 infield.py ARM ..
import glob,os,sys,json,numpy as np,pandas as pd
QS=[5,10,25,50,75,90,95]; MLBQ={2024:{'R':[-40.7,-37.8,-29.1,-17.1,1.0,18.3,27.7],'L':[-24.3,-16.1,.4,17.7,30.3,37.8,40.7],'spread':3.5,'RvR':-16.7,'RvL':-17.8,'LvR':18.1,'LvL':15.2}}
def refs():
    f=os.path.dirname(os.path.abspath(__file__))+'/out/583-balls-2026.txt'
    if not os.path.exists(f): return
    o={}
    for l in open(f):
        w=l.split('MLB',1)[-1].split('|')[0].split()
        for a,b in (('R bat, every ball 85 up','R'),('L bat, every ball 85 up','L'),('R bat, 85 up v R','RvR'),('R bat, 85 up v L','RvL'),('L bat, 85 up v R','LvR'),('L bat, 85 up v L','LvL')):
            if l.strip().startswith(a+' '): v=[float(x) for x in w[:7]]; o[b]=v if len(b)==1 else v[3]
        if l.strip().startswith('MLB') and 'batter seasons:' in l: o['spread']=float(l.split('batter seasons:')[1].split('|')[0])
    MLBQ[2026]=o
def true(d): d=d.assign(h=d.groupby('key').cumcount()%2); n=d.groupby('key').pl.size(); u=d[d.key.isin(n[n>=100].index)].groupby(['key','h']).pl.mean().unstack(); return max(np.cov(u[0],u[1])[0,1],0)**.5,len(u)
def row(a,SE,Y=(2024,2025)):
    refs(); m=MLBQ.get(Y[0]); f=lambda v,k:' '.join(k%x for x in v); o=[]
    for s in SE: d=pd.concat([pd.read_csv(p,sep='\t',usecols=['stand','p_throws','inplay','launch_speed','launch_angle','spray','batter','home_team'],low_memory=False) for p in sorted(glob.glob('/root/w/ours/%s-%d.d/pitches*.gz'%(a,s)))]); d['launch_angle']=d.launch_angle if os.environ.get('RAW') else np.floor(d.launch_angle+np.random.default_rng(s+900).uniform(-.05,.05,len(d))+.5); o.append(d[(d.inplay==1)&(d.launch_angle<10)&d.spray.notna()&(d.home_team!='MTL')].assign(seed=s))
    d=pd.concat(o,ignore_index=True); d['pl']=np.where(d.stand=='R',-d.spray,d.spray); d['key']=d.seed.astype(str)+'|'+d.batter.astype(str)+d.stand; h=d[d.launch_speed>=85]; print("  the infield's row (583): low balls 85 mph up, degrees, right field plus, 5 10 25 50 75 90 95")
    for S in 'RL': x=h[h.stand==S]; v=np.percentile(x.spray,QS); e=np.std([np.median(x[x.seed==s].spray) for s in SE],ddof=1)/len(SE)**.5 if len(SE)>1 else 0; print('    %s-handed bat: %s%s | middle\'s error %.2f | middle v R %+.1f, v L %+.1f%s'%('right' if S=='R' else 'left',f(v,'%+.1f'),' | MLB %s | less MLB %s'%(f(m[S],'%+.1f'),f(v-np.array(m[S]),'%+.1f')) if m else '',e,*[x[x.p_throws==p].spray.median() for p in 'RL'],' (less MLB %+.1f, %+.1f)'%tuple(x[x.p_throws==p].spray.median()-m[S+'v'+p] for p in 'RL') if m else ''))
    t,n=true(d); t2=true(h)[0]; print('    true spread between batters of the mean direction, all low balls: %.1f degrees (%d batter seasons of 100 up)%s; 85 up alone %.1f'%(t,n,', MLB %.1f'%m['spread'] if m else '',t2)); return d
if __name__=='__main__':
    for a in sys.argv[1:]: print(a); [row(a,[int(x) for x in os.environ['SEEDS'].split()],y) for y in ((2024,2025),(2026,))]
