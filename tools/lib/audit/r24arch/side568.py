# The architect's check of 564's part 1 and its number (1) (564a): MLB's slope of the place met (inches out front) by the pitch's side
# (feet inside, within 1 ft), by kind and hand pair, touched swings 2024-25 (2026 beside): a line through eight equal steps' medians, as 564's.
# Then the own hand's part with the hitter, height, both speeds and movement held: the coefficient on same hand x feet inside.
import glob,pandas as pd,numpy as np
c=['game_pk','game_date','batter','pitcher','stand','p_throws','pitch_type','release_speed','plate_x','plate_z','pfx_x','pfx_z','description','bat_speed','intercept_ball_minus_batter_pos_y_inches']
m=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda x:x in c,low_memory=False) for f in sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*.tsv.gz'))]).reset_index(drop=True).rename(columns={'intercept_ball_minus_batter_pos_y_inches':'y'})
for k in ('release_speed','plate_x','plate_z','pfx_x','pfx_z','bat_speed','y'): m[k]=pd.to_numeric(m[k],errors='coerce').astype(float)
K={'FF':'FF','SI':'SI','FC':'FC','SL':'SL','ST':'SL','SV':'SL','CU':'CU','KC':'CU','CH':'CH','FS':'CH'}; m['k']=m.pitch_type.map(K); m['yr']=m.game_date.astype(str).str[:4].astype(int)
fb=m[m.pitch_type.isin(['FF','SI'])].groupby('pitcher').release_speed.mean(); m['rel']=m.release_speed-m.pitcher.map(fb)
T=m[m.k.notna()&m.y.notna()&(m.bat_speed>=50)&m.description.isin(['foul','hit_into_play','foul_tip'])].dropna(subset=['plate_x','plate_z','rel','pfx_x','pfx_z']).copy()
T['ins']=T.plate_x*np.where(T.stand=='R',-1.,1.); T['arm']=T.pfx_x*np.where(T.p_throws=='R',-1.,1.); T['same']=(T.stand==T.p_throws).astype(float); T['pr']=T.stand+' v '+T.p_throws
def sl(d,g=8):
    d=d[d.ins.abs()<=1]
    if len(d)<1500: return np.nan
    o=np.argsort(d.ins.values); X=np.array_split(d.ins.values[o],g); Z=np.array_split(d.y.values[o],g); return np.polyfit([t.mean() for t in X],[np.median(t) for t in Z],1)[0]
print(len(T),'touched swings | MLB slope of the place met, in a foot inside: 2024-25 (2026)')
print('%-4s'%''+''.join('%16s'%p for p in ('R v R','R v L','L v L','L v R')))
for k in ('FF','SI','FC','SL','CU','CH'):
    print('%-4s'%k+''.join('%9.1f (%4.1f)'%(sl(T[(T.k==k)&(T.pr==p)&(T.yr<2026)]),sl(T[(T.k==k)&(T.pr==p)&(T.yr==2026)])) for p in ('R v R','R v L','L v L','L v R')))
print('own hand x feet inside, hitter (his mean and his own slope by side) and the rest held; error by redrawing pitchers')
for lab,w in (('all kinds, 24-25',T.yr<2026),('all kinds, 2026',T.yr==2026),('fastballs (FF SI), 24-25',(T.yr<2026)&T.k.isin(['FF','SI'])),('slow (FC SL CU CH), 24-25',(T.yr<2026)&~T.k.isin(['FF','SI'])),('left-handed hitters, 24-25',(T.yr<2026)&(T.stand=='L')),('right-handed hitters, 24-25',(T.yr<2026)&(T.stand=='R'))):
    d=T[w&(T.ins.abs()<=1)].copy(); kd=pd.get_dummies(d.k).values.astype(float)
    def fit(d,kd):
        X=np.c_[kd,kd*d.ins.values[:,None],d.plate_z,d.ins**2,d.plate_z**2,d.release_speed,d.rel,d.arm,d.pfx_z,kd*d.same.values[:,None],d.same*d.ins]
        # the hitter held: his own mean and his own slope by side taken off every column (within-hitter)
        g=d.batter.values; 
        def within(v):
            s=pd.Series(v).groupby(g).transform('mean').values; return v-s
        y=within(d.y.values); Xw=np.column_stack([within(X[:,i]) for i in range(X.shape[1])]); return np.linalg.lstsq(Xw,y,rcond=None)[0][-1]
    b=fit(d,kd); rng=np.random.default_rng(3); cdx=pd.factorize(d.pitcher.values)[0]; od=np.argsort(cdx,kind='stable'); G=np.split(od,np.cumsum(np.bincount(cdx))[:-1]); r=[]
    for _ in range(25):
        j=np.concatenate([G[t] for t in rng.integers(0,len(G),len(G))]); r.append(fit(d.iloc[j],kd[j]))
    print('  %-28s %+.2f in a foot (%.2f), %d swings'%(lab,b,np.std(r),len(d)))
