# MLB's own hard flies for toss25.js and wallscan.py (521a's table): b.pkl and balls.f32 in OUT.   python3 flies.py OUT [MINEV]
import sys,glob,numpy as np,pandas as pd; from multiprocessing import Pool
N=['inplay','bunt','launch_speed','launch_angle','hc_x','hc_y','attack_angle']; C=N+['events','stand','home_team']; lo=float(sys.argv[2]) if len(sys.argv)>2 else 95
def one(p): d=pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False); d=d.assign(**{c:pd.to_numeric(d[c],errors='coerce').astype(float) for c in N}); return d[(d.inplay==1)&(d.bunt!=1)&(d.home_team!='COL')&(d.launch_speed>=lo)&d.launch_angle.between(25,50)&d.hc_x.notna()]
if __name__=='__main__':
    with Pool(4) as P: b=pd.concat(P.map(one,sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*'))),ignore_index=True)
    raw=np.degrees(np.arctan2(b.hc_x-126,205-b.hc_y)); b['pull']=np.where(b.stand=='R',-raw,raw); b=b[b.pull.abs()<55].reset_index(drop=True); b['pull']=b.pull.clip(-44.6,44.6); b['launch_angle']=b.launch_angle*1.; aa=b.attack_angle.where(b.attack_angle.between(-30,50)).fillna(4+.3*b.launch_angle)
    la=b.launch_angle+np.random.default_rng(1).uniform(-.5,.5,len(b)); np.column_stack([b.launch_speed,la,b.pull,aa,b.stand=='L']).astype('<f4').tofile(sys.argv[1]+'/balls.f32'); b.to_pickle(sys.argv[1]+'/b.pkl')
    P_=['SD','SEA','LAD','NYM','WSH','STL','ATL','PHI','CIN','MIL','TEX']; u=b[b.home_team.isin(P_)]; o=~u.events.isin(['single','double','triple','home_run']); print(len(b),len(u),[(v,o[u.launch_speed>=v].groupby(pd.cut(u.launch_angle,[25,30,35,40,50.01],right=False),observed=False).mean().round(3).tolist()) for v in (90,95,96,97,98,100)])
