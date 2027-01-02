import numpy as np, pandas as pd, warnings; warnings.simplefilter('ignore')
SIDE=[(-45,-30),(-30,-15),(-15,0),(0,15),(15,30),(30,45.01)]
def load():
    d=pd.read_pickle('/tmp/claude-0/s/436410762147/scratchpad/v34/selection/all.pkl')
    d['tilt_na']=d.swing_path_tilt.isna()
    d=d[(d.home_team!='COL')&d.launch_speed.notna()&d.launch_angle.notna()&d.hc_x.notna()&d.hit_distance_sc.notna()].copy()
    sg=np.where(d.stand=='R',-1,1)
    d['p']=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y))*sg
    d=d[d.p.abs()<=45].copy(); sg=np.where(d.stand=='R',-1,1)
    d['ad']=-d.attack_direction          # test34: raw column correlates -.8 with pull-plus landing, both hands
    d['hcr']=2.495*np.hypot(d.hc_x-126,205-d.hc_y)   # feet from the hit coordinates (approx scale)
    d['px']=d.plate_x*np.where(d.stand=='R',-1,1)     # plus = inside? (catcher view: plate_x plus is toward 1B side; R batter stands at minus x) -> plus = away for R after flip... sign only matters as a control
    d['hi']=(d.launch_angle>=30)&(d.launch_angle<46)
    d['ev88']=d.launch_speed>=88
    ev=d.events
    d['out3']=np.where(ev=='home_run','hr',np.where(ev.isin(['field_out','sac_fly','sac_fly_double_play','double_play','force_out','fielders_choice_out','triple_play']),'caught',np.where(ev.isin(['single','double','triple']),'landed','other')))
    return d
def design(x,yr=True,pfine=0):
    v=(x.launch_speed-97)/10; l=(x.launch_angle-35)/10; pc=(x.p-x.p.mean())/10
    X=[np.ones(len(x)),v,v*v,l,l*l,v*l,pc]
    if pfine>=2: X+=[pc*pc]
    if pfine>=3: X+=[pc**3, pc*v, pc*l]
    if yr:
        for y in (2025,2026):
            c=(x.y==y)*1.
            if c.std()>0: X.append(c)
    return X
def ols(X,y,cl=None,w=None):
    X=np.column_stack(X) if isinstance(X,list) else X
    b=np.linalg.lstsq(X,y,rcond=None)[0]; e=y-X@b; n,k=X.shape
    XtXi=np.linalg.pinv(X.T@X)
    se=np.sqrt(np.diag(XtXi)*(e@e)/(n-k))
    sec=None
    if cl is not None:
        codes,_=pd.factorize(cl); G=codes.max()+1
        S=np.zeros((G,k)); np.add.at(S,codes,X*e[:,None])
        V=XtXi@(S.T@S)@XtXi*(G/(G-1))*((n-1)/(n-k)); sec=np.sqrt(np.diag(V))
    return b,se,sec,e
def fit(x,cols,yr=True,pfine=0,extra=None,fe=None,cluster='batter'):
    """x: frame already filtered and dropna'd. returns n, coef[cols], se, clustered se"""
    X=design(x,yr,pfine)
    if extra is not None: X+=extra(x)
    if fe is not None:
        D=pd.get_dummies(x[fe],drop_first=True).values.astype(float); D=D[:,D.std(0)>0]
        X+=[D[:,i] for i in range(D.shape[1])]
    k0=len(X); X+=[(x[c]-x[c].mean()).values/10 for c in cols]
    y=x.hit_distance_sc.values.astype(float)
    b,se,sec,e=ols(X,y,x[cluster].values if cluster else None)
    return len(x),b[k0:],se[k0:],(sec[k0:] if sec is not None else None),e
def row(d,nm,base,cols=('attack_angle','swing_path_tilt'),show='swing_path_tilt',byyear=True,minn=300,need=(),**kw):
    """prints per side: n, coef (ols se; batter-cluster se), and the three yearly coefs + their sd"""
    cols=list(cols); print(nm); out=[]
    for a,b_ in SIDE:
        x=d[base&(d.p>=a)&(d.p<b_)].dropna(subset=cols+['attack_angle']+list(need))
        if len(x)<minn: print('  %4d/%-4d too few (%d)'%(a,b_,len(x))); out.append(None); continue
        n,b,se,sec,e=fit(x,cols,**kw); s=''
        for c in ([show] if isinstance(show,str) else show):
            i=cols.index(c); s+=' %s %+5.1f (%.1f; cl %.1f)'%(c[:9],b[i],se[i],sec[i])
            if byyear:
                ys=[]
                for yy in (2024,2025,2026):
                    xx=x[x.y==yy]
                    if len(xx)<minn//2: ys.append(np.nan); continue
                    kw2=dict(kw); kw2['yr']=False
                    ys.append(fit(xx,cols,**kw2)[1][i])
                s+=' yrs %+.1f %+.1f %+.1f sd %.1f'%(ys[0],ys[1],ys[2],np.nanstd(ys,ddof=1))
        print('  %4d/%-4d n %5d%s'%(a,b_,n,s)); out.append((n,b,se,sec))
    return out
