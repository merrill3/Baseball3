# 7b2f6i (598): Savant's rounding undone: each row gets the joint error (his place, feet aside) of a like row of P0's world, where the truth is known (other half of the games for P0's own). Worlds Ud Un (P0's), Wd Wn (today's, P0's errors), Kd Kn (MLB's rows).   python3 -W ignore unblur.py
import sys; sys.argv=['man.py','READ']; exec(open('man.py').read().split("if __name__")[0]); from scipy.spatial import cKDTree
X=np.fromfile('/root/w/q.f32','f4').reshape(-1,7); S=np.fromfile('/root/w/st-F.f32','f4').reshape(-1,16); q=pd.read_pickle('/root/w/q.pkl'); at=pd.Series(np.arange(len(q)),q.ab).groupby(level=0).first(); r=np.random.default_rng(12)
def mid(m,mlb):   # what Savant wrote, on the cells' middles, nothing of my own dice in it
    m=m.copy(); X=[m.sx+7,m.sy-6.5,m.ix+7,m.iy-6.5] if mlb else [GX(m.sx_),GY(m.sy_),GX(m.ix_),GY(m.iy_)]; X=[np.asarray(v,float) for v in X]; ft=np.asarray(m.ft,float) if mlb else np.round(m.ft).values; ds,dp=np.arctan2(X[0],X[1]),np.arctan2(X[2],X[3]); deep,pdd=np.hypot(X[0],X[1]),np.hypot(X[2],X[3]); m['cells']=deep*np.sin(dp-ds); u=np.degrees(np.arctan2(X[2]-X[0],X[3]-X[1])-np.arctan2(-X[0],-X[1])); u=(u+180)%360-180; way=np.array(m.way.tolist(),dtype=str); lat=np.char.startswith(way,'Lat'); sg=np.where(way=='Lateral-1B',-1.,1.)
    u=np.where(lat,sg*np.clip(np.where(np.sign(u)==sg,np.abs(u),90.),*CUT),np.where(np.abs(u)<=CUT[0],u,np.sign(u)*CUT[0])); m['own']=-ft*np.sin(np.radians(u))*np.clip(deep/pdd,.8,1.4); m['ds']=np.degrees(ds); m['deep']=deep; m['ft_']=ft; m['wy']=np.where(lat,sg,0.); return m
def like(m): return np.c_[m.own.values/2,m.ft_.values/1.5,m.wy.values*4,np.clip(m['cells'].values,-60,60)/8,m.deep.values/15,np.nan_to_num(m.s_.values,nan=1.)/.12,(m.ds.values-m.pos.map({5:-28,6:-12,4:12}).values)/7]
def put_(m,D,z,half):
    m=m.copy(); d1,d2,d3=np.zeros((3,len(m)))
    for p in (4,5,6):
        for t in (0,1):
            for h in ((0,1) if half else (None,)):
                k=((m.pos==p)&(m.st==t)).values.copy(); e=((D.pos==p)&(D.st==t)).values.copy()
                if h is not None: k&=(m.ab.values//1000%2==h); e&=(D.ab.values//1000%2!=h)
                E=D[e]; _,j=cKDTree(like(E)).query(like(m[k]),k=8); j=j[np.arange(len(j)),r.integers(0,8,len(j))]; g=E.iloc[j]; d1[k]=(np.degrees(np.arctan2(g.sx_,g.sy_))-g.ds).values; d2[k]=(np.hypot(g.sx_,g.sy_)-g.deep).values; d3[k]=(g.true-g.own).values
    m['ds']+=d1; m['deep']+=d2; m['own']+=d3; i=at[m.ab].values; x=X[i].copy(); s=S[i].copy(); x[:,2]=m.ds+np.degrees(np.arcsin(np.clip(m.own/m.deep,-.6,.6))); x[:,6]=m.deep.clip(60,170); k=m.pos.values.astype(int)-3; j=np.arange(len(m)); s[j,4*k],s[j,4*k+1],s[j,4*k+2],s[j,4*k+3]=m.ds,m.deep,0,0
    x.astype('f4').tofile('/root/w/%s.f32'%z); s.astype('f4').tofile('/root/w/st%s.f32'%z); m.to_pickle('/root/w/w%s.pkl'%z); print(z,len(m),'moved, feet, sd %.1f'%d3.std())
L=lambda z:mid(pd.read_pickle('/root/w/w%s.pkl'%z),False)
for c in 'dn': D=L('P'+c); put_(D,D,'U'+c,True); put_(L('T'+c),D,'W'+c,False); e=mid(pd.read_pickle('/root/w/same.pkl'),True); put_(e,D,'K'+c,False)
