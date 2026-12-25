# The 3D collision against MLB's own fair balls, one by one: the miss up or down is taken from the launch, then direction and exit speed are told (state.md 509d).   python3 cyl3dmlb.py YEAR [N]
import pandas as pd,numpy as np,glob,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from cyl3d import hit; from multiprocessing import Pool; from scipy.optimize import minimize; from scipy.stats import norm
W='pitch_type stand p_throws plate_x plate_z launch_speed launch_angle hc_x hc_y bat_speed attack_angle attack_direction swing_path_tilt inplay bunt vx0 vy0 vz0 ax ay az release_spin_rate spin_axis release_speed batter intercept_ball_minus_batter_pos_x_inches intercept_ball_minus_batter_pos_y_inches'.split(); LE=np.arange(-5,41,5.); DG=np.linspace(-2.5,2.5,61)
def load(p): d=pd.read_csv(p,sep='\t',usecols=W,low_memory=False); return d[(d.inplay==1)&(d.bunt!=1)]
def chunk(z):
    n=len(z); g=lambda c:np.repeat(z[c].values[:,None],len(DG),1); vp=np.repeat(z[['px','py','pz']].values[:,None],len(DG),1); wp=np.repeat(z[['wx','wy','wz']].values[:,None],len(DG),1); P=np.full((n,len(LE)),np.nan); E=P.copy(); la0=z.launch_angle.values
    for j,L in enumerate(LE):
        ev,la,pu,_,_=hit(vp,wp,g('bat_speed'),g('attack_angle'),g('a'),g('swing_path_tilt'),g('a')+L,0,DG)
        for i in range(n):
            k=np.argmax(la[i]); m=np.argmin(la[i,:k+1]); u=slice(m,k+1)
            if la[i,m]<la0[i]<la[i,k]: P[i,j]=np.interp(la0[i],la[i,u],pu[i,u]); E[i,j]=np.interp(la0[i],la[i,u],ev[i,u])
    return P,E
def nll(m,s,p): return -np.sum(norm.logpdf(p,m,s)-np.log(norm.cdf((45-m)/s)-norm.cdf((-45-m)/s)+1e-12))
if __name__=='__main__':
    N=int((sys.argv[2:] or [16000])[0])
    with Pool(4) as p:
        d=pd.concat(p.map(load,sorted(glob.glob(f'/root/b3-audit/ruled/pitches-{sys.argv[1]}-*'))))
        for c in W[3:]: d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
        d=d.dropna(subset=W[3:]); d=d[d.bat_speed>50]; g=np.degrees(np.arctan2(d.hc_x-126.,205.-d.hc_y)); d['pull']=np.where(d.stand=='L',g,-g); d['a']=-d.attack_direction; d['u']=d.launch_angle-d.attack_angle
        d=d[(d.pull.abs()<45)&(d.a.abs()<30)&d.u.abs().lt(25)]; d=d.sample(min(N,len(d)),random_state=1); t=(-d.vy0-np.sqrt(d.vy0**2-2*d.ay*(50-1.4)))/d.ay; M=np.where(d.stand=='L',-1,1)/1.46667
        d['px']=(d.vx0+d.ax*t)*M; d['py']=(d.vy0+d.ay*t)/1.46667; d['pz']=(d.vz0+d.az*t)/1.46667; w=d.release_spin_rate*.1047; q=np.radians(d.spin_axis); d['wx']=w*np.cos(q); d['wy']=0.; d['wz']=w*np.sin(q)*np.where(d.stand=='L',-1,1)
        R=p.map(chunk,[d.iloc[i::32] for i in range(32)]); d=pd.concat([d.iloc[i::32] for i in range(32)])
    P=np.concatenate([r[0] for r in R]); E=np.concatenate([r[1] for r in R]); ok=np.isfinite(P).all(1); print(sys.argv[1],N,'balls, told',ok.mean().round(3)); d=d[ok]; P,E=P[ok],E[ok]; p,a,u,T=d.pull.values,d.a.values,d.u.values,d.swing_path_tilt.values; tn=np.tan(np.radians(T)); h=np.random.default_rng(1).random(len(p))<.5; I=np.arange(len(p))
    def at(Q,L): x=np.clip((L-LE[0])/5,0,len(LE)-1.001); i=x.astype(int); f=x-i; return Q[I,i]*(1-f)+Q[I,i+1]*f
    for nm,F,v0 in(('ours: centre, bat share, 1.15 tan(tilt)',lambda v:v[0]+v[1]*a-1.15*tn*u,[15,1.6,2.6]),('3D, barrel faces as it travels (nothing fitted)',lambda v:at(P,0*a),[2.6]),('3D, faces L further round',lambda v:at(P,v[0]+0*a),[15,2.6]),('3D, L grows with tilt',lambda v:at(P,v[0]+v[1]*(T-32)),[15,.3,2.6]),('3D, L by tilt and bat direction',lambda v:at(P,v[0]+v[1]*(T-32)+v[2]*a),[15,.3,.1,2.6])):
        r=minimize(lambda v:nll(F(v)[h],np.exp(v[-1]),p[h]),v0,method='Nelder-Mead',options=dict(maxiter=1500)).x; m=F(r); print('  %-50s'%nm,np.round(r[:-1],2),'spread %.2f'%np.exp(r[-1]),'surprise on the other half %.4f'%(nll(m[~h],np.exp(r[-1]),p[~h])/(~h).sum())); last=r
    e=at(E,15+0*a); x=d.launch_speed.values/e; print('exit speed, real over told on the sweet spot: by launch less bat angle, 50th and 90th'); print('  ',{f'{b} to {b+10}':tuple(np.percentile(x[(u>=b)&(u<b+10)],[50,90]).round(3)) for b in range(-25,25,10)}); ty=d.pitch_type.replace({'KC':'CU'}).values; print('  ',{k:tuple(np.percentile(x[ty==k],[10,50,90]).round(3)) for k in 'FF SI FC SL ST CU CH FS'.split()})
    # Along the bat: how far from the body the ball was met, less the same hitter's own best place (each half of a hitter's balls read from the place the other half gives).
    d=d.assign(x=x,rho=np.hypot(d[W[-2]],d[W[-1]])); d['k']=np.arange(len(d))%2; o=[]
    for _,z in d.groupby('batter'):
        if len(z)<120: continue
        for k in(0,1): y=z[z.k!=k]; b=y[y.x>=y.x.quantile(.6)].rho.median(); w=z[z.k==k]; o.append(pd.DataFrame(dict(off=w.rho-b,x=w.x,t=w.t if 't' in w else w.pitch_type)))
    o=pd.concat(o); g=o.groupby(pd.cut(o.off,[-20,-10,-7,-5,-3,-1,1,3,5,7,20])).x; m=g.median(); print('exit speed, real over told, by inches nearer (below 0) or further than the hitter\'s best place: median, 90th (balls)'); print('  ',{str(k):(round(g.get_group(k).median()/m.max(),3),round(g.get_group(k).quantile(.9)/m.max(),3),len(g.get_group(k))) for k in g.groups})
    f=lambda s:float(hit(np.array([0,-85.67,-7.5]),np.array([-240.9,0,0]),72,10,0,32,15,s,0)[0]); print('   its own curve:',{s:round(f(s)/f(0),3) for s in(-6,-4,-2,0,2,4)})
