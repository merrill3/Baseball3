# 7b2f7 (624): the plays run again with every ball along its WRITTEN direction (as if that were the truth), like for like: MLB's rows (Kw) and our own (P0's Uw, today's Ww) written the same way: his start on its 15 ft square, the direction as it was. The square's blur is undone as unblur.py does: each row gets the start's error of a like row of P0's world (the other half of the games for P0's own).   run.py worlds7.py [MEND]
import sys; MEND='MEND' in sys.argv; sys.argv=['man.py','READ']; exec(open('man.py').read().split("if __name__")[0]); from scipy.spatial import cKDTree
X=np.fromfile('/root/w/q.f32','f4').reshape(-1,7); S=np.fromfile('/root/w/st-M.f32','f4').reshape(-1,16); q=pd.read_pickle('/root/w/q.pkl'); at=pd.Series(np.arange(len(q)),q.ab).groupby(level=0).first(); r=np.random.default_rng(12); W_=q.p.values
def mid(m,mlb):
    m=m.copy(); sx,sy=(m.sx+7,m.sy-6.5) if mlb else (GX(m.sx_),GY(m.sy_)); sx,sy=np.asarray(sx,float),np.asarray(sy,float); m['deep']=np.hypot(sx,sy); m['ds']=np.degrees(np.arctan2(sx,sy)); i=at[m.ab].values; m['dir']=W_[i] if mlb else np.degrees(np.arctan2(m.ix_,m.iy_)); m['far_']=X[i][:,6] if mlb else np.where(m.st==1,np.hypot(m.ix_,m.iy_).clip(60,180),200.); m['own']=m.deep*np.sin(np.radians(m.dir-m.ds)); return m
def like(m): return np.c_[m.own.values/2,m.deep.values/15,np.nan_to_num(m.s_.values,nan=1.)/.12,(m.ds.values-m.pos.map({5:-28,6:-12,4:12}).values)/7]
def put_(m,D,z,half):
    m=m.copy(); d1,d2=np.zeros((2,len(m)))
    for p in (4,5,6):
        for t in (0,1):
            for h in ((0,1) if half else (None,)):
                k=((m.pos==p)&(m.st==t)).values.copy(); e=((D.pos==p)&(D.st==t)).values.copy()
                if h is not None: k&=(m.ab.values//1000%2==h); e&=(D.ab.values//1000%2!=h)
                E=D[e]; _,j=cKDTree(like(E)).query(like(m[k]),k=8); j=j[np.arange(len(j)),r.integers(0,8,len(j))]; g=E.iloc[j]; d1[k]=(np.degrees(np.arctan2(g.sx_,g.sy_))-g.ds).values; d2[k]=(np.hypot(g.sx_,g.sy_)-g.deep).values
    m['ds']+=d1; m['deep']+=d2; m['own']=m.deep*np.sin(np.radians(m.dir-m.ds)); i=at[m.ab].values; x=X[i].copy(); s=S[i].copy(); x[:,2]=m.dir; x[:,6]=m.far_; k=m.pos.values.astype(int)-3; j=np.arange(len(m)); s[j,4*k],s[j,4*k+1],s[j,4*k+2],s[j,4*k+3]=m.ds,m.deep,0,0
    x.astype('f4').tofile('/root/w/%s.f32'%z); s.astype('f4').tofile('/root/w/st%s.f32'%z); m.to_pickle('/root/w/w%s.pkl'%z); print(z,len(m),'feet aside 10 25 50 75 90 by position:',' / '.join(' '.join('%.0f'%v for v in np.percentile(m.own[m.pos==p],[10,25,50,75,90])) for p in (5,6,4)))
L=lambda z:mid(pd.read_pickle('/root/w/w%s.pkl'%z),False)
D=L('Pd')
if MEND: T_=L('Td'); put_(T_,T_,'Vw',True); put_(D,T_,'Yw',False); sys.exit()   # 624a, try 1: errors from the world of the legs asked: today's own list (Vw), P0's list read by today's (Yw)
put_(D,D,'Uw',True); put_(L('Td'),D,'Ww',False); e=pd.read_pickle('/root/w/same.pkl'); e=e[e.ab.isin(at.index)].reset_index(drop=True); put_(mid(e,True),D,'Kw',False)
