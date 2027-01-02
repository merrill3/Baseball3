# 7b2g4g (752): shared. Every swing, MLB's (balls in play, fouls, misses) and ours (rec752's 46 columns), on the same names. Counts and fitted numbers only.
import sys,os; HG=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HG,'../r24-07b2g4e')); import lib749; from lib749 import *
SW=NM+['balls','st','bytime','push','row']; UC='game_pk game_year at_bat_number pitch_number batter des description stand home_team launch_speed launch_angle intercept_ball_minus_batter_pos_y_inches plate_x plate_z release_speed bat_speed balls strikes pitch_type'.split()
RES=('missed','foul','fair'); KN=('fastballs','breaking','off-speed'); VN=('fast under 93','fast 93 to 96','fast 96 up','slow under 80','slow 80 to 86','slow 86 up'); STEP=np.arange(-8,9)
def _rd(f):
    d=pd.read_csv(f,low_memory=False,encoding='utf-8-sig',usecols=UC); d['bunt']=d.des.fillna('').str.lower().str.contains('bunt'); return d.drop(columns='des')
def theirs():
    p=W+'/m752.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    L=[]; K=['game_pk','at_bat_number','pitch_number']
    with Pool(4) as P:
        for j,k in ((2,'bip'),(1,'foul'),(0,'miss')):
            d=pd.concat(P.map(_rd,sorted(glob.glob(W+'/%s/%s-*.csv'%(k,k)))),ignore_index=True); n=len(d); d=d.drop_duplicates(K); print(k,'rows',n,'kept',len(d),d.description.value_counts().to_dict()); L.append((d[~d.bunt] if j==2 else d[d.description=='foul'] if j==1 else d).assign(res=j))
    d=pd.concat(L,ignore_index=True); n=len(d); d=d.drop_duplicates(K); print('in two lists:',n-len(d)); d=d[d.home_team!='COL'].reset_index(drop=True); R=(d.stand=='R').values; s=np.where(R,-1.,1.); pt=d.pitch_type.fillna('')
    m=pd.DataFrame(dict(y=d.game_year,game=d.game_pk,who=pd.factorize(d.batter)[0],R=R,mph=d.release_speed,ins=d.plate_x*s,z=d.plate_z,bs=d.bat_speed,dep=d.intercept_ball_minus_batter_pos_y_inches,la=d.launch_angle,ev=d.launch_speed,balls=d.balls,st=d.strikes,res=d.res,tip=d.description=='foul_tip',blocked=d.description=='swinging_strike_blocked'))
    m['kind']=np.where(pt.isin(['FF','SI','FC']),0,np.where(pt.isin(['CH','FS','FO','SC']),2,1)); m['unit']=m.who*2+R; m.to_pickle(p); return m
def mine():
    p=W+'/o752.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    pk=ours3(); L=[]; at=0
    for s in SEEDS:
        d=pd.DataFrame(np.fromfile(O+'joined3-%d.sw.f32'%s,'f4').reshape(-1,46).astype(float),columns=SW); d['y']=s; t=(d.route>0).values; n=int(t.sum()); d['evp']=np.nan; b=pk.iloc[at:at+n]; assert (d.row[t].values==np.arange(n)).all() and np.abs(b.bs.values-d.bs[t].values).max()<1e-3; d.loc[t,'evp']=b.ev.values; at+=n; L.append(d)
    assert at==len(pk); d=pd.concat(L,ignore_index=True); d=d[d.high!=1].reset_index(drop=True); t=d.type.round().astype(int); d['R']=d.R==1; d['res']=np.where(d.route==0,0,np.where(d.route>=6,2,1)); d['kind']=np.where(t<=2,0,np.where(t>=6,2,1)); d['who']=d.who.astype(int); d['unit']=pd.factorize(d.y*1e5+d.who*2+d.R)[0]; d['tip']=False
    d['meets']=d.dep; d.loc[d.res==0,'dep']=np.nan; d['la0']=d.la; d['la']=np.round(d.la)
    d=d[['y','game','who','unit','R','mph','ins','z','bs','dv','dvT','hz','dep','meets','la','ev','evp','balls','st','res','tip','kind','route','bytime','push','tm','woff','reach','mean','wide']]; d.to_pickle(p); return d
def prep(q,base='all'): # bat speed 50 up, less the unit's own mean over all tracked swings or touched only; 50 swings or more; within 10
    q=q[q[['bs','ins','mph','z']].notna().all(axis=1)&(q.bs>=50)]; b=q if base=='all' else q[q.res>0]; g=b.groupby('unit').bs; q=q.assign(d=q.bs-q.unit.map(g.mean()),nu=q.unit.map(g.size()).fillna(0)); q=q[(q.nu>=50)&(q.d.abs()<=10)].reset_index(drop=True); q['k']=np.round(q.d).astype(int); return cuts752(q)
def cuts752(q):
    q['v']=np.where(q.kind==0,np.digitize(q.mph,[93,96]),3+np.digitize(q.mph,[80,86])); q['sd']=np.digitize(q.ins,SI); q['ht']=np.digitize(q.z,HT); q['two']=q.st>=2; return q
SI=HT=None
def thirds(m): # MLB's own thirds of all swings, for both sides
    global SI,HT; SI=np.nanpercentile(m.ins,[100/3,200/3]); HT=np.nanpercentile(m.z,[100/3,200/3]); return SI,HT
isM=lambda q:q.y.iloc[0]>2000
def sh(y,q,w=None): # 100 x a share (or a mean): value, error: MLB the larger of batters and years, ours the seasons
    y=np.asarray(y,float); w=np.ones(len(y)) if w is None else w
    if len(y)<30: return np.nan,np.nan
    N=w.sum(); m=(y*w).sum()/N; g=pd.DataFrame(dict(a=y*w,b=w)).groupby(q.y.values).sum(); g=g.a/g.b; s=g.std(ddof=1)/np.sqrt(len(g))
    if isM(q): r=np.bincount(pd.factorize(q.who)[0],(y-m)*w); s=max(s,np.sqrt((r**2).sum())/N)
    return m,s
def steps(y,q,w=None): return np.array([sh(y[i],q[i],None if w is None else w[i]) if i.sum()>=30 else (np.nan,np.nan) for i in ((q.k==s).values for s in STEP)])
def rise(y,q,a=0,b=6): # step b less step a, with its error
    def one(q,y): return y[(q.k==b).values].mean()-y[(q.k==a).values].mean()
    v=one(q,y); Y=[one(q[(q.y==t)],y[(q.y==t).values]) for t in sorted(q.y.unique())]; s=np.std(Y,ddof=1)/np.sqrt(len(Y))
    if isM(q):
        i,j=(q.k==a).values,(q.k==b).values; f=pd.factorize(q.who)[0]; r=np.bincount(f,np.where(j,(y-y[j].mean())/j.sum(),0)-np.where(i,(y-y[i].mean())/i.sum(),0)); s=max(s,np.sqrt((r**2).sum()))
    return v,s
def held(y,q): # the steps inside cells of kind, speed class, side, height and strikes; level = the side's own share
    q=q[q.k.abs()<=8]; y=np.asarray(y,float)[q.index]; c=pd.factorize(q.kind*1000+q.v*100+q.sd*20+q.ht*2+q.two)[0]; X=np.zeros((len(q),17)); X[np.arange(len(q)),q.k+8]=1
    def fit(i):
        C=c[i]; n=np.maximum(np.bincount(C,minlength=c.max()+1),1); dm=lambda v:v-(np.bincount(C,v,len(n))/n)[C]; A=np.column_stack([dm(v) for v in X[i].T]); Y=dm(y[i]); I=np.linalg.pinv(A.T@A); b=I@(A.T@Y); return b,A,Y,I
    al=np.ones(len(q),bool); b,A,Y,I=fit(al); n=X.sum(0); lev=y.mean()-(b*n).sum()/n.sum(); B=np.array([fit((q.y==t).values)[0] for t in sorted(q.y.unique())]); R=B[:,14]-B[:,8]; r=b[14]-b[8]; s=R.std(ddof=1)/np.sqrt(len(R))
    if isM(q): e=Y-A@b; f=pd.factorize(q.who)[0]; S=np.column_stack([np.bincount(f,A[:,j]*e) for j in range(17)]); V=I@(S.T@S)@I; s=max(s,np.sqrt(V[14,14]+V[8,8]-2*V[14,8]))
    return b+lev,(r,s)
def row(n,t,f='%5.1f'): print('  %-26s'%n,' '.join('   ..' if np.isnan(x) else f%x for x in t))
def both(): m=theirs(); o=mine(); thirds(m); return m,o
