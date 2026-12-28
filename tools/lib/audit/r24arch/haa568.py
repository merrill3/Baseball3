# The architect's candidate for 564's "own hand x side" (564a): is it the hand, or the angle the ball comes in at? The side is read at the
# front of the plate, the ball is met farther out or deeper, and a ball crossing toward the hitter is at another side there. So the slope of
# the place met by side should go with the ball's sideways angle at the plate (from vx0, vy0, ax, ay), whoever throws it.
import glob,pandas as pd,numpy as np
c=['game_pk','game_date','batter','pitcher','stand','p_throws','pitch_type','release_speed','plate_x','plate_z','pfx_x','pfx_z','description','bat_speed','intercept_ball_minus_batter_pos_y_inches','vx0','vy0','ax','ay']
m=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda x:x in c,low_memory=False) for f in sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*.tsv.gz'))]).reset_index(drop=True).rename(columns={'intercept_ball_minus_batter_pos_y_inches':'y'})
for k in ('release_speed','plate_x','plate_z','pfx_x','pfx_z','bat_speed','y','vx0','vy0','ax','ay'): m[k]=pd.to_numeric(m[k],errors='coerce').astype(float)
K={'FF':'FF','SI':'SI','FC':'FC','SL':'SL','ST':'SL','SV':'SL','CU':'CU','KC':'CU','CH':'CH','FS':'CH'}; m['k']=m.pitch_type.map(K); m['yr']=m.game_date.astype(str).str[:4].astype(int)
fb=m[m.pitch_type.isin(['FF','SI'])].groupby('pitcher').release_speed.mean(); m['rel']=m.release_speed-m.pitcher.map(fb)
T=m[m.k.notna()&m.y.notna()&(m.bat_speed>=50)&m.description.isin(['foul','hit_into_play','foul_tip'])].dropna(subset=['plate_x','plate_z','rel','pfx_x','pfx_z','vx0','vy0','ax','ay']).copy()
vyf=-np.sqrt(T.vy0**2-2*T.ay*(50-17/12)); t=(vyf-T.vy0)/T.ay; vxf=T.vx0+T.ax*t; sg=np.where(T.stand=='R',-1.,1.)
T['haa']=np.degrees(np.arctan((vxf*sg)/np.abs(vyf)))
T['ins']=T.plate_x*sg; T['arm']=T.pfx_x*np.where(T.p_throws=='R',-1.,1.); T['same']=(T.stand==T.p_throws).astype(float); T['pr']=T.stand+' v '+T.p_throws
T=T[T.ins.abs()<=1]
def sl(d,g=8):
    if len(d)<1500: return np.nan
    o=np.argsort(d.ins.values); X=np.array_split(d.ins.values[o],g); Z=np.array_split(d.y.values[o],g); return np.polyfit([t.mean() for t in X],[np.median(t) for t in Z],1)[0]
print(len(T),'touched swings within a foot of the middle. Each cell 2024-25: the ball\'s angle toward the hitter (degrees, middle); MLB\'s slope of the place by side (in a foot)')
R=[]
for k in ('FF','SI','FC','SL','CU','CH'):
    o=[]
    for p in ('R v R','R v L','L v L','L v R'):
        d=T[(T.k==k)&(T.pr==p)&(T.yr<2026)]; s=sl(d); a=d.haa.median(); o.append('%+5.1f %4.1f'%(a,s)); 
        if s==s: R.append((a,s,len(d),k,p))
    print('  %-3s'%k+' | '.join(o))
R=pd.DataFrame(R,columns=['a','s','n','k','p']); b=np.polyfit(R.a,R.s,1,w=R.n**.5); R['e']=R.s-np.polyval(b,R.a)
print('across the %d cells: slope = %.2f %+.2f x angle; r %.2f; left over (root mean square) %.2f in a foot, from %.2f about the mean'%(len(R),b[1],b[0],np.corrcoef(R.a,R.s)[0,1],(R.e**2).mean()**.5,R.s.std(ddof=0)))
print('   left over by own hand: %+.2f; other hand: %+.2f'%(R.e[R.p.isin(['R v R','L v L'])].mean(),R.e[~R.p.isin(['R v R','L v L'])].mean()))
print('swing by swing, the hitter held (within-hitter), height, both speeds, movement held; coefficient on own hand x feet inside (error by redrawing pitchers):')
def within(v,g): return v-pd.Series(v).groupby(g).transform('mean').values
def fit(d,kd,form):
    base=[kd,d.plate_z,d.ins**2,d.plate_z**2,d.release_speed,d.rel,d.arm,d.pfx_z,kd*d.same.values[:,None]]
    if form=='kinds': base+=[kd*d.ins.values[:,None]]
    if form=='angle': base+=[d.ins,d.haa,d.haa*d.ins]
    if form=='both': base+=[kd*d.ins.values[:,None],d.haa,d.haa*d.ins]
    X=np.column_stack(base+[d.same*d.ins]); g=d.batter.values; y=within(d.y.values,g); Xw=np.column_stack([within(X[:,i],g) for i in range(X.shape[1])]); cf=np.linalg.lstsq(Xw,y,rcond=None)[0]
    return cf[-1],(cf[-2] if form!='kinds' else np.nan),((y-Xw@cf)**2).mean()**.5
for lab,w in (('2024-25',T.yr<2026),('2026',T.yr==2026)):
    d=T[w].copy(); kd=pd.get_dummies(d.k).values.astype(float); cdx=pd.factorize(d.pitcher.values)[0]; od=np.argsort(cdx,kind='stable'); G=np.split(od,np.cumsum(np.bincount(cdx))[:-1]); rng=np.random.default_rng(3)
    for form,txt in (('kinds','a slope for each kind'),('angle','one slope and the angle x side, no kinds'),('both','a slope for each kind and the angle x side')):
        b0=fit(d,kd,form); r=[]
        for _ in range(20):
            j=np.concatenate([G[t] for t in rng.integers(0,len(G),len(G))]); r.append(fit(d.iloc[j],kd[j],form)[0])
        print('  %-8s %-46s own hand x side %+.2f (%.2f) | angle x side %+.2f in a foot a degree | scatter left %.3f in'%(lab,txt,b0[0],np.std(r),b0[1],b0[2]))
