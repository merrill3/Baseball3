# 7b2g10: reads the bat's markers from the OpenBiomechanics C3D files (Driveline, CC BY-NC-SA 4.0, kept outside the repository): each bat's own rigid shape, its pose frame by frame, each file's swing. Writes /root/obp/pose.pkl.   python -I -W ignore bat10.py
import glob,os,sys,numpy as np,pandas as pd,ezc3d,pickle; from multiprocessing import Pool
R='/home/user/drivelineresearch/openbiomechanics/baseball_hitting/data/'; IN=39.3701; NM=['Marker%d'%i for i in range(1,11)]
def files():   # each file and its row in the tables: by the order of the swings, held to the exit speed in the file's name
    m=pd.read_csv(R+'metadata.csv'); fs=[f for f in sorted(glob.glob('/root/obp/raw/c3d/*/*.c3d')) if 'model' not in f]; d=pd.DataFrame([os.path.basename(f)[:-4].split('_') for f in fs],columns='user session ht wt side sw ev'.split()); d['f']=fs; d['session']=d.session.astype(int); d['sw']=d.sw.astype(int); d['ev']=d.ev.astype(float)/10; m['k']=m.session_swing.str.split('_').str[1].astype(int); o=[]
    for s,g in m.groupby('session'):
        c=d[d.session==s].sort_values('sw'); u=set()
        for r in g.sort_values('k').itertuples():
            x=c[(abs(c.ev-r.exit_velo_mph_x)<.06)&~c.index.isin(u)]
            if len(x): u.add(x.index[0]); o.append((r.session_swing,s,r.hitter_side,x.f.iloc[0]))
    return pd.DataFrame(o,columns=['ss','session','side','f'])
def read(f):   # frames x 10 x 3 in inches, nan where a marker is lost
    c=ezc3d.c3d(f); P=c['data']['points']; L=c['parameters']['POINT']['LABELS']['value']; o=np.full((P.shape[2],10,3),np.nan)
    for i,n in enumerate(NM):
        if n in L: j=L.index(n); p=P[:3,j].T*IN; p[(P[3,j]<0)|(abs(p).sum(1)<1e-6)]=np.nan; o[:,i]=p
    return o
def kabsch(T,X):   # T: k x 3 template, X: n x k x 3 all there; rotation and shift taking T to X, and the miss
    a=T.mean(0); b=X.mean(1); H=np.einsum('ki,nkj->nij',T-a,X-b[:,None]); U,S,V=np.linalg.svd(H); d=np.sign(np.linalg.det(np.einsum('nji,nkj->nik',V,U))); D=np.zeros((len(X),3,3)); D[:,0,0]=D[:,1,1]=1; D[:,2,2]=d; Q=np.einsum('nji,njk,nlk->nil',V,D,U); t=b-np.einsum('nij,j->ni',Q,a); r=np.sqrt(((np.einsum('nij,kj->nki',Q,T)+t[:,None]-X)**2).sum(2).mean(1)); return Q,t,r
def shape(Xs):   # the bat's own shape from every frame with all of its markers
    X=np.concatenate(Xs); use=np.isfinite(X[:,:,0]).mean(0)>.5; X=X[:,use]; X=X[np.isfinite(X).all((1,2))]; X=X[np.random.default_rng(1).permutation(len(X))[:1500]]; T=X[0]-X[0].mean(0)
    for _ in range(12):
        Q,t,r=kabsch(T,X); B=np.einsum('nji,nkj->nki',Q,X-t[:,None]); T=np.median(B[r<=np.quantile(r,.7)],0); T=T-T.mean(0)
    return use,T,np.median(r)
def pose(X,use,T):
    X=X[:,use]; n=len(X); Q=np.full((n,3,3),np.nan); t=np.full((n,3),np.nan); r=np.full(n,np.nan); ok=np.isfinite(X[:,:,0]); key=ok@(1<<np.arange(ok.shape[1]))
    for k in np.unique(key):
        s=key==k; m=ok[s][0]
        if m.sum()<3 or (T[m].max(0)-T[m].min(0)).max()<12: continue
        Q[s],t[s],r[s]=kabsch(T[m],X[s][:,m])
    return Q,t,r,ok.sum(1)
def session(a):
    s,g=a; Xs=[read(f) for f in g.f]; use,T,e=shape(Xs); i=np.flatnonzero(use); 
    return dict(s=s,side=g.side.iloc[0],use=i,T=T,e=e,ss=list(g.ss),P=[pose(X,use,T) for X in Xs])
if __name__=='__main__':
    F=files(); print('files tied to a row: %d of %d'%(len(F),len(pd.read_csv(R+'metadata.csv'))))
    with Pool(4) as P: S=P.map(session,list(F.groupby('session')),chunksize=1)
    pickle.dump(S,open('/root/obp/pose.pkl','wb')); print('bats %d; markers a bat %s; how far the markers miss a rigid bat, inches, 10 50 90: %s'%(len(S),pd.Series([len(x['use']) for x in S]).value_counts().to_dict(),np.quantile([x['e'] for x in S],[.1,.5,.9]).round(3)))
