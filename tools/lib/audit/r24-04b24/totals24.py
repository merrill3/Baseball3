# 510c's season totals and the hits MLB's hitters get on our balls (balls.py's way), from exported seasons.   python3 -I totals24.py NAME=DIR,DIR ..
import sys,glob,numpy as np,pandas as pd; from multiprocessing import Pool; from scipy.spatial import cKDTree
U='game_pk home_team events inplay bunt stand hc_x hc_y spray launch_speed launch_angle bat_score post_bat_score swing whiff foul'.split(); K=['single','double','triple','home_run']; X=lambda d:np.c_[d.launch_speed,d.launch_angle*1.2,d.pull*.5]
def load(p):
    d=pd.read_csv(p,sep='\t',usecols=lambda c:c in U,low_memory=False)
    for c in U:
        if c in d and c not in('events','stand','home_team'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    r=d.spray if 'spray' in d and d.spray.notna().any() else np.degrees(np.arctan2(d.hc_x-126.,205.-d.hc_y)); d['pull']=np.where(d.stand=='L',r,-r); return d
def mlb(p): d=load(p); return d[(d.inplay==1)&(d.bunt!=1)&(d.home_team!='COL')&d.launch_speed.notna()&d.launch_angle.notna()&(d.pull.abs()<=45)]
def ours(ps):
    d=pd.concat([load(p) for p in ps]); e=d.events.fillna(''); G=2*d.game_pk.nunique(); n=lambda k:(e==k).sum()/G; pa=(e!='').sum(); nab=e.isin(['','walk','hit_by_pitch','sac_fly','sac_bunt','intent_walk','catcher_interf','sac_fly_double_play']); h=e.isin(K).sum(); q=d[(d.inplay==1)&(d.bunt!=1)&d.launch_speed.notna()]; g=q[q.launch_angle<10]; k=e.str.startswith('strikeout').sum()
    b=q[q.pull.abs()<=45]; s=b.sample(20000,random_state=1); dp=e.isin(['grounded_into_double_play','double_play','sac_fly_double_play','triple_play']).sum()/G
    return [n('home_run'),n('double'),n('triple'),g.events.isin(K).mean(),dp,(d.post_bat_score-d.bat_score).sum()/G,h/(~nab).sum(),100*k/pa,100*(e=='walk').sum()/pa,100*d.foul.sum()/(d.foul.sum()+d.inplay.sum()),100*b.events.isin(K).mean()],X(s)
if __name__=='__main__':
    A=[a.partition('=')[::2] for a in sys.argv[1:]]; J=[(n,glob.glob(x+'/pitches-*')) for n,v in A for x in v.split(',')]
    with Pool(4) as p: M=pd.concat(p.map(mlb,sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*')))); R=p.map(ours,[j[1] for j in J],chunksize=1)
    T=cKDTree(X(M)); H=M.events.isin(K).values.astype(float); E=np.column_stack([M.events.eq(k).values for k in K]).astype(float); print('MLB: hits for 100 fair balls %.2f; %s'%(100*H.mean(),' '.join('%.2f'%x for x in 100*E.mean(0)))); L=['homers','doubles','triples','hits on grounders','double plays','runs','average','K %','BB %','fouls % of contact','hits a 100 balls']
    B=[(1.104,1.185),(1.516,1.642),(.1225,.1513),(.2633,.2741)]
    for n in dict.fromkeys(j[0] for j in J):
        r=np.array([x[0] for j,x in zip(J,R) if j[0]==n]); m=r.mean(0); Z=np.concatenate([x[1] for j,x in zip(J,R) if j[0]==n]); y=E[T.query(Z,k=15,workers=4)[1]].mean(1).mean(0)*100
        print(n,len(r),'seasons |',' | '.join('%s %.4g%s'%(l,m[i],(' OUT' if i<4 and not B[i][0]<=m[i]<=B[i][1] else '')) for i,l in enumerate(L)),'| MLB\'s hitters on our balls %.2f: %s'%(y.sum(),' '.join('%.2f'%v for v in y)),'| by season HR',' '.join('%.3f'%v for v in r[:,0]),'2B',' '.join('%.3f'%v for v in r[:,1]))
