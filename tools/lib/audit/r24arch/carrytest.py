# Gemini's answer on the carry's spread, tested on MLB's files (the architect, Dec 27, 2026).  python3 -I carry.py
import glob,sys,numpy as np,pandas as pd
from multiprocessing import Pool
C=['game_pk','events','stand','launch_speed','launch_angle','hc_x','hc_y','hit_distance_sc','home_team','attack_angle','pitch_type','release_spin_rate','bunt','inplay','description']
def one(p):
    try: d=pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False)
    except Exception as e: return None
    for c in ('launch_speed','launch_angle','hc_x','hc_y','hit_distance_sc','attack_angle','release_spin_rate'):
        if c in d: d[c]=pd.to_numeric(d[c],errors='coerce')
    d=d[d.launch_angle.between(14,49.5)&d.launch_speed.between(88,104)&d.hit_distance_sc.notna()&d.hc_x.notna()].copy()
    d['y']=int(p.split('pitches-')[1][:4]); return d
ps=sorted(glob.glob('/root/b3-audit/ruled/pitches-*.gz'))+sorted(glob.glob('/root/b3-audit/cache-v3/**/pitches-202[123]-*.gz',recursive=True))
with Pool(4) as P: d=pd.concat([x for x in P.map(one,ps) if x is not None],ignore_index=True)
d=d[~d.events.isin(['catcher_interf'])&d.events.notna()]
raw=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y)); d['p']=np.where(d.stand=='R',-raw,raw); d=d[d.p.abs()<40&(d.home_team!='COL')] if False else d[(d.p.abs()<40)&(d.home_team!='COL')]
d['R']=(d.stand=='R')*1.; d['kind']=np.where(d.events=='home_run','homer',np.where(d.events.isin(['single','double','triple']),'hit','out'))
print('balls by year',d.groupby('y').size().to_dict())
B=[(14,18),(18,22),(22,26),(26,30),(30,34),(34,38),(38,42),(42,46),(46,50)]
def resid(q):
    X=np.c_[np.ones(len(q)),q.launch_speed,q.launch_speed**2,q.launch_angle,q.launch_angle**2,q.p,q.p**2,q.R,q.R*q.p,q.launch_speed*q.launch_angle]; b=np.linalg.lstsq(X,q.hit_distance_sc.values,rcond=None)[0]; return q.hit_distance_sc.values-X@b
sd=lambda e:(np.quantile(e,.84)-np.quantile(e,.16))/2 if len(e)>30 else np.nan
d['band']=-1; d['r']=np.nan
for i,(u,v) in enumerate(B):
    k=(d.launch_angle>=u)&(d.launch_angle<v)&d.y.isin([2024,2025,2026]); d.loc[k,'band']=i; d.loc[k,'r']=resid(d[k])
    k2=(d.launch_angle>=u)&(d.launch_angle<v)&d.y.isin([2021,2022]); d.loc[k2,'band']=i; d.loc[k2,'r']=resid(d[k2]) if k2.sum()>200 else np.nan
    k3=(d.launch_angle>=u)&(d.launch_angle<v)&(d.y==2023); d.loc[k3,'band']=i; d.loc[k3,'r']=resid(d[k3]) if k3.sum()>200 else np.nan
N=d[d.y>=2024]; T=lambda xs:' '.join('%5.1f'%x for x in xs)
print('launch bands 14 to 50 by 4. Spread of distance (ft; half the 16-84 % range) after speed, launch, direction, side are taken out, 88-104 mph, no Denver')
print('all 2024-26            ',T([sd(N.r[N.band==i]) for i in range(9)]),'| n',[int((N.band==i).sum()) for i in range(9)])
print('plain sd               ',T([N.r[N.band==i].std() for i in range(9)]))
for k in ('hit','out','homer'): print('%-23s'%('only '+k+'s'),T([sd(N.r[(N.band==i)&(N.kind==k)]-N.r[(N.band==i)&(N.kind==k)].mean()) for i in range(9)]),'| mean',T([N.r[(N.band==i)&(N.kind==k)].mean() for i in range(9)]),'| share',T([100*((N.band==i)&(N.kind==k)).sum()/max(1,(N.band==i).sum()) for i in range(9)]))
# between games and within
def comp(q):
    g=q.groupby('game_pk').r; n=g.size(); m=g.mean(); k=len(n); Nn=n.sum(); gm=q.r.mean(); ssb=(n*(m-gm)**2).sum(); ssw=((q.r-q.game_pk.map(m))**2).sum(); msb=ssb/(k-1); msw=ssw/(Nn-k); n0=(Nn-(n**2).sum()/Nn)/(k-1); vb=max(0,(msb-msw)/n0); return np.sqrt(vb),np.sqrt(msw)
# trim tails for variance components
Nt=N[N.r.abs()<45]
cc=[comp(Nt[Nt.band==i]) for i in range(9)]; print('between games (sd)     ',T([c[0] for c in cc])); print('within a game (sd)     ',T([c[1] for c in cc]))
# one game effect across all bands: do a game's low and high flies move together?
gm=Nt.assign(lo=Nt.band<=3).groupby(['game_pk','lo']).r.mean().unstack().dropna(); print('a game\'s mean residual, flies under 30 against over 30: r = %.2f over %d games'%(np.corrcoef(gm[True],gm[False])[0,1],len(gm)))
roofs={'dome (TB 2024)':lambda q:(q.home_team=='TB')&(q.y==2024),'roof that moves (ARI HOU MIA MIL SEA TEX TOR)':lambda q:q.home_team.isin(['ARI','AZ','HOU','MIA','MIL','SEA','TEX','TOR']),'open air':lambda q:~q.home_team.isin(['ARI','AZ','HOU','MIA','MIL','SEA','TEX','TOR','TB'])}
for n,f in roofs.items(): q=N[f(N)]; print('%-23s'%n[:23],T([sd(q.r[q.band==i]-q.r[q.band==i].mean()) for i in range(9)]),'| n',[int((q.band==i).sum()) for i in range(9)])
q=Nt[roofs['open air'](Nt)]; cc=[comp(q[q.band==i]) for i in range(9)]; print('open air: between games',T([c[0] for c in cc]))
q=Nt[roofs['roof that moves (ARI HOU MIA MIL SEA TEX TOR)'](Nt)|roofs['dome (TB 2024)'](Nt)]; cc=[comp(q[q.band==i]) for i in range(9)]; print('roofed: between games  ',T([c[0] for c in cc]))
for yy,nm in (([2021,2022],'2021-22 (100 frames)'),([2023],'2023 (300 frames)'),([2024,2025,2026],'2024-26')): q=d[d.y.isin(yy)]; print('%-23s'%nm,T([sd(q.r[q.band==i].dropna()) for i in range(9)]),'| n',[int((q.band==i).sum()) for i in range(9)])
# spin's marks: attack angle and pitch kind
N=N.assign(fb=N.pitch_type.isin(['FF','SI','FC'])*1.)
print('ft of carry for a degree more attack angle (same launch, so a flatter bat = more backspin)',T([np.polyfit(q.attack_angle,q.r,1)[0] if len(q:=N[(N.band==i)&N.attack_angle.notna()&(N.r.abs()<45)])>200 else np.nan for i in range(9)]))
print('its error                                                                              ',T([q.r.std()/q.attack_angle.std()/np.sqrt(len(q)) if len(q:=N[(N.band==i)&N.attack_angle.notna()&(N.r.abs()<45)])>200 else np.nan for i in range(9)]))
print('share of the spread it explains, %                                                      ',T([100*np.corrcoef(q.attack_angle,q.r)[0,1]**2 if len(q:=N[(N.band==i)&N.attack_angle.notna()&(N.r.abs()<45)])>200 else np.nan for i in range(9)]))
print('fastballs less breaking and off-speed, ft                                               ',T([N.r[(N.band==i)&(N.fb==1)&(N.r.abs()<45)].mean()-N.r[(N.band==i)&(N.fb==0)&(N.r.abs()<45)].mean() for i in range(9)]))
