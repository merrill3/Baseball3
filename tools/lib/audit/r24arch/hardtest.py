# The outside answer on hard, low balls: its tests, on MLB 2024 to 2026 (state.md 521c).   python3 -I hardtest.py CACHE.pkl
# Peak: the .85 quantile of exit speed over the most the swing can give, a parabola in launch whose top moves with the attack angle: top = p0 + p1 x (attack - 8). SE from 12 resamples.
import pandas as pd,numpy as np,glob,sys,os; from multiprocessing import Pool
C='pitch_type stand plate_x plate_z release_speed vaa pfx_z launch_speed launch_angle inplay bunt attack_angle attack_direction swing_path_tilt bat_speed intercept_ball_minus_batter_pos_x_inches intercept_ball_minus_batter_pos_y_inches'.split(); X='intercept_ball_minus_batter_pos_x_inches'; Y=X.replace('_x_','_y_')
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False)
    for c in d:
        if c not in('pitch_type','stand'): d[c]=pd.to_numeric(d[c],errors='coerce')
    d['y']=int(os.path.basename(p)[8:12]); return d[(d.inplay==1)&(d.bunt!=1)&d.launch_angle.notna()&d.launch_speed.notna()&d.attack_angle.notna()&d.bat_speed.notna()]
def fit(L,A,v,t=.85,slope=True):
    F=[np.ones(len(L)),L,L*L,A,A*A]+([A*L] if slope else []); F=np.array(F).T; w=np.ones(len(L))
    for _ in range(25):
        W=F*w[:,None]; b=np.linalg.solve(W.T@F,W.T@v); r=v-F@b; w=np.where(r>0,t,1-t)/np.maximum(abs(r),.004)
    d=b[5] if slope else 0; return -b[1]/2/b[2],-d/2/b[2],b[2]*1e4
def peak(q,win=25,t=.85,slope=True,n=12):
    q=q[(q.launch_angle-q.attack_angle).abs()<win]; L,A,v=[q[c].values.astype(float) for c in('launch_angle','attack_angle','sq')]; A=A-8; r=np.random.default_rng(1); f=fit(L,A,v,t,slope); B=np.array([fit(*(z[i] for z in (L,A,v)),t,slope) for i in (r.integers(0,len(L),len(L)) for _ in range(n))]); s=B.std(0); return f,s,len(q)
def show(n,q,**k): f,s,m=peak(q,**k); print('  %-34s n %6d  top at attack 8: %5.1f (%.1f)  a degree of attack: %4.2f (%.2f)  bend %5.2f (%.2f) | mean attack %.1f'%(n,m,f[0],s[0],f[1],s[1],f[2],s[2],q.attack_angle.mean()),flush=True)
if __name__=='__main__':
    c=sys.argv[1]
    if os.path.exists(c): M=pd.read_pickle(c)
    else:
        with Pool(4) as P: M=pd.concat(P.map(one,[p for y in (2024,2025,2026) for p in glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)])).reset_index(drop=True); M.to_pickle(c)
    M['sq']=M.launch_speed/(1.2242*M.bat_speed+.2242*.9*M.release_speed); M=M[M.bat_speed.between(64,84)&M.attack_angle.between(-10,28)].copy(); M['in']=np.where(M.stand=='R',-M.plate_x,M.plate_x); print('pfx_z median, four-seamers',M[M.pitch_type=='FF'].pfx_z.median() if 'pfx_z' in M else None)
    show('all',M); [show('  %d'%y,M[M.y==y]) for y in (2024,2025,2026)]
    print('Test 1: four-seamers, high backspin, one fall, by bat tilt'); F=M[(M.pitch_type=='FF')&M.vaa.between(-5.5,-4.5)]; F=F[F.pfx_z>(1.2 if F.pfx_z.abs().median()<4 else 14.4)]; show('all of them',F)
    for a,b in ((0,28),(28,36),(36,70)): show('tilt %d to %d'%(a,b),F[F.swing_path_tilt.between(a,b)])
    for a,b in ((0,28),(28,32),(32,36),(36,70)): show('every pitch, tilt %d to %d'%(a,b),M[M.swing_path_tilt.between(a,b)])
    print('Test 2A: attack 6 to 10, middle pitches, by how fast the attack angle climbs'); q=M[M.attack_angle.between(6,10)&(M.plate_x.abs()<.5)&M.plate_z.between(2,3)].copy(); q['k']=q.bat_speed*np.sin(np.radians(q.swing_path_tilt)); z=q.k.quantile([0,.25,.5,.75,1]).values
    for a,b in zip(z,z[1:]): show('climb rate %.0f to %.0f'%(a,b),q[q.k.between(a,b)],slope=False)
    print('by fall and spin'); [show('fall %d to %d'%(a,b),M[(-M.vaa).between(a,b)]) for a,b in ((3,5),(5,6),(6,7.5),(7.5,9),(9,14))]; [show(t,M[M.pitch_type==t]) for t in ('FF','SI','SL','CU','CH')]
    print('Test 2B: exit speed, bat 71-75, pitch 90-96, 98th and 90th percentile by launch'); q=M[M.bat_speed.between(71,75)&M.release_speed.between(90,96)].copy(); L=[-25,-15,-5,5,10,15,25,35]; m=q[X].median(); my=q[Y].median(); print('  medians of contact x, y',round(m,1),round(my,1))
    for n,k in (('all',q),('middle and outer, x near',q[(q['in']<.28)&((q[X].abs()-abs(m)).abs()<3)]),('inner third',q[q['in']>.28]),('x and y near, middle',q[(q['in'].abs()<.4)&((q[X].abs()-abs(m)).abs()<3)&((q[Y]-my).abs()<3)])):
        g=k.groupby(pd.cut(k.launch_angle+.01,L),observed=False).launch_speed; print('  %-26s n %5d'%(n,len(k)),'98th',' '.join('%5.1f'%v for v in g.quantile(.98)),'| 90th',' '.join('%5.1f'%v for v in g.quantile(.9)))
