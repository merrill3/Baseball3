# 564a, second look (guarding my own pooled number): by cell, what the angle leaves, and whether the release's line (the hand's part of the
# angle) and the break's part work alike. chord: the angle of the straight line from release to the plate, toward the hitter; brk: angle - chord.
import glob,pandas as pd,numpy as np
c=['game_date','batter','pitcher','stand','p_throws','pitch_type','release_speed','plate_x','description','bat_speed','intercept_ball_minus_batter_pos_y_inches','vx0','vy0','ax','ay','release_pos_x','release_extension']
m=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda x:x in c,low_memory=False) for f in sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*.tsv.gz'))]).reset_index(drop=True).rename(columns={'intercept_ball_minus_batter_pos_y_inches':'y'})
for k in ('release_speed','plate_x','bat_speed','y','vx0','vy0','ax','ay','release_pos_x','release_extension'): m[k]=pd.to_numeric(m[k],errors='coerce').astype(float)
K={'FF':'FF','SI':'SI','FC':'FC','SL':'SL','ST':'SL','SV':'SL','CU':'CU','KC':'CU','CH':'CH','FS':'CH'}; m['k']=m.pitch_type.map(K); m['yr']=m.game_date.astype(str).str[:4].astype(int)
fb=m[m.pitch_type.isin(['FF','SI'])].groupby('pitcher').release_speed.mean(); m['rel']=m.release_speed-m.pitcher.map(fb)
T=m[m.k.notna()&m.y.notna()&(m.bat_speed>=50)&m.description.isin(['foul','hit_into_play','foul_tip'])].dropna(subset=['plate_x','rel','vx0','vy0','ax','ay','release_pos_x','release_extension']).copy()
vyf=-np.sqrt(T.vy0**2-2*T.ay*(50-17/12)); t=(vyf-T.vy0)/T.ay; vxf=T.vx0+T.ax*t; sg=np.where(T.stand=='R',-1.,1.)
T['haa']=np.degrees(np.arctan((vxf*sg)/np.abs(vyf))); T['chord']=np.degrees(np.arctan((T.plate_x-T.release_pos_x)*sg/(60.5-T.release_extension-17/12))); T['brk']=T.haa-T.chord
T['ins']=T.plate_x*sg; T['pr']=T.stand+' v '+T.p_throws; T=T[T.ins.abs()<=1]
def sl(d,g=8):
    o=np.argsort(d.ins.values); X=np.array_split(d.ins.values[o],g); Z=np.array_split(d.y.values[o],g); return np.polyfit([t.mean() for t in X],[np.median(t) for t in Z],1)[0]
for Y,lab in (((2024,2025),'2024-25'),((2026,),'2026')):
    R=[]
    for k in ('FF','SI','FC','SL','CU','CH'):
        for p in ('R v R','R v L','L v L','L v R'):
            d=T[(T.k==k)&(T.pr==p)&T.yr.isin(Y)]
            if len(d)>=1500: R.append((k,p,d.haa.median(),d.chord.median(),d.brk.median(),d.rel.median(),sl(d),len(d)))
    R=pd.DataFrame(R,columns=['k','p','haa','chord','brk','rel','s','n']); w=R.n**.5
    def f(cols):
        X=np.c_[np.ones(len(R)),R[cols].values]; W=np.diag(w); cf=np.linalg.lstsq(W@X,W@R.s.values,rcond=None)[0]; e=R.s-X@cf; return cf,e
    print(lab,'%d cells; slopes about their mean %.2f in a foot'%(len(R),R.s.std(ddof=0)))
    R['slowc']=R.chord*-R.rel   # the release's line x mph under the fastball
    for cols in (['haa'],['chord'],['chord','brk'],['haa','slowc'],['chord','brk','slowc']):
        cf,e=f(cols); print('   slope ~ %-22s coefficients %s | left over %.2f'%(' + '.join(cols),' '.join('%+.2f'%x for x in cf),(e**2).mean()**.5))
    cf,e=f(['haa']); R['e1']=e; cf,e=f(['chord','brk','slowc']); R['e3']=e
    if lab=='2024-25': print(R.assign(haa=R.haa.round(1),chord=R.chord.round(1),brk=R.brk.round(1),rel=R.rel.round(1),s=R.s.round(1),e1=R.e1.round(1),e3=R.e3.round(1))[['k','p','haa','chord','brk','rel','s','e1','e3']].to_string(index=False))
