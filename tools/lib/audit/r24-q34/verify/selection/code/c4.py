import sys; sys.path.insert(0,"/tmp/claude-0/s/436410762147/scratchpad/v34/selection/code")
from lib import *
import lib
d=load(); B=d.hi&d.ev88
COLS=['attack_angle','swing_path_tilt']
def Xy(x,extra=None):
    X=design(x); 
    if extra: X+=extra(x)
    k0=len(X); X+=[(x[c]-x[c].mean()).values/10 for c in COLS]; return np.column_stack(X),x.hit_distance_sc.values.astype(float),k0+1
def qreg(X,y,q=.5,it=60):
    b=np.linalg.lstsq(X,y,rcond=None)[0]
    for _ in range(it):
        e=y-X@b; w=np.where(e>0,q,1-q)/np.maximum(np.abs(e),1e-3); Xw=X*w[:,None]; b=np.linalg.solve(X.T@Xw,Xw.T@y)
    return b
def huber(X,y,c=1.345,it=40):
    b=np.linalg.lstsq(X,y,rcond=None)[0]
    for _ in range(it):
        e=y-X@b; s=np.median(np.abs(e))/.6745; w=np.minimum(1,c*s/np.maximum(np.abs(e),1e-9)); Xw=X*w[:,None]; b=np.linalg.solve(X.T@Xw,Xw.T@y)
    return b
def boot(f,x,n=120,seed=1):
    rng=np.random.default_rng(seed); ids=x.batter.values; u=np.unique(ids); idx={k:np.flatnonzero(ids==k) for k in u}; r=[]
    X,y,j=Xy(x)
    for _ in range(n):
        s=np.concatenate([idx[k] for k in rng.choice(u,len(u))]); r.append(f(X[s],y[s])[j])
    return np.std(r,ddof=1)
print('CHECK 6. robustness (launch 30-45, 88 up). tilt coef per 10 deg; errors by batter-cluster bootstrap (120 draws); then the three years')
for nm,f in (('median regression',qreg),('Huber fit',huber)):
    print('6.',nm)
    for a,b_ in SIDE:
        x=d[B&(d.p>=a)&(d.p<b_)].dropna(subset=COLS); X,y,j=Xy(x); b=f(X,y)[j]; se=boot(f,x)
        ys=[]
        for yy in (2024,2025,2026):
            xx=x[x.y==yy]; Xq,yq,jq=Xy(xx); keep=Xq.std(0)>0; keep[0]=True; jj=int(keep[:jq].sum()); ys.append(f(Xq[:,keep],yq)[jj])
        print('  %4d/%-4d n %5d tilt %+5.1f (%.1f) yrs %+.1f %+.1f %+.1f sd %.1f'%(a,b_,len(x),b,se,ys[0],ys[1],ys[2],np.std(ys,ddof=1)))
print('6. trimmed: drop the 5% largest |residuals| of the plain fit, fit again (ols se; cluster se)')
for a,b_ in SIDE:
    x=d[B&(d.p>=a)&(d.p<b_)].dropna(subset=COLS); n,b,se,sec,e=fit(x,COLS); k=np.abs(e)<=np.quantile(np.abs(e),.95); n2,b2,se2,sec2,e2=fit(x[k],COLS)
    print('  %4d/%-4d n %5d tilt %+5.1f (%.1f; cl %.1f) | residual sd all %.1f, skew %.2f, share beyond 3 sd %.3f'%(a,b_,n2,b2[1],se2[1],sec2[1],e.std(),((e-e.mean())**3).mean()/e.std()**3,(np.abs(e)>3*e.std()).mean()))
print('6. cells')
row(d,'6a. 95 to 101 mph alone',d.hi&d.launch_speed.between(95,101))
row(d,'6b. 88 to 95',d.hi&(d.launch_speed>=88)&(d.launch_speed<95))
row(d,'6c. 101 up',d.hi&(d.launch_speed>101),minn=200)
row(d,'6d. launch 30-37',(d.launch_angle>=30)&(d.launch_angle<38)&d.ev88)
row(d,'6e. launch 38-45',(d.launch_angle>=38)&(d.launch_angle<46)&d.ev88)
row(d,'6f. launch 30-33',(d.launch_angle>=30)&(d.launch_angle<34)&d.ev88,byyear=False)
row(d,'6g. launch 25-29 (where does the middle turn positive?)',(d.launch_angle>=25)&(d.launch_angle<30)&d.ev88,byyear=False)
row(d,'6h. launch 46-55',(d.launch_angle>=46)&(d.launch_angle<56)&d.ev88,byyear=False)
print('6i. exact cells: fixed effect for each 2 mph x 2 deg launch x 5 deg direction x year cell (tilt and climb demeaned inside cells)')
for a,b_ in SIDE:
    x=d[B&(d.p>=a)&(d.p<b_)].dropna(subset=COLS).copy()
    x['cell']=(x.launch_speed//2).astype(int).astype(str)+'_'+(x.launch_angle//2).astype(int).astype(str)+'_'+(x.p//5).astype(int).astype(str)+'_'+x.y.astype(str)
    g=x.groupby('cell'); n=g.launch_speed.transform('size'); x=x[n>=2]; g=x.groupby('cell')
    Z=np.column_stack([(x[c]-g[c].transform('mean')).values/10 for c in COLS+['launch_speed','launch_angle','p']]); y=(x.hit_distance_sc-g.hit_distance_sc.transform('mean')).values.astype(float)
    b=np.linalg.lstsq(Z,y,rcond=None)[0]; e=y-Z@b; dof=len(x)-g.ngroups-Z.shape[1]; XtXi=np.linalg.inv(Z.T@Z); se=np.sqrt(np.diag(XtXi)*(e@e)/dof)
    print('  %4d/%-4d n %5d cells %4d tilt %+5.1f (%.1f)'%(a,b_,len(x),g.ngroups,b[1],se[1]))
