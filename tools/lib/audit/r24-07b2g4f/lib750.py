# 7b2g4f (750): one table for each side with the same names, and the shared fits. Counts and fitted numbers only.
import sys,os; H5=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H5,'../r24-07b2g4e')); import lib749; from lib749 import *
MIN=30
COLS='game_pk game_year at_bat_number pitch_number batter des description stand home_team launch_speed launch_angle hc_x hc_y attack_angle attack_direction intercept_ball_minus_batter_pos_y_inches plate_x plate_z release_speed bat_speed strikes pitch_type'.split()
def rd(f):
    d=pd.read_csv(f,low_memory=False,encoding='utf-8-sig',usecols=COLS); d['bunt']=d.des.fillna('').str.lower().str.contains('bunt'); return d.drop(columns='des')
def M(): # MLB: every touched ball, Colorado out, tracked or not
    p=W+'/m750.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    L=[]
    with Pool(4) as P:
        for k,key in (('bip',['game_pk','at_bat_number']),('foul',['game_pk','at_bat_number','pitch_number'])):
            d=pd.concat(P.map(rd,sorted(glob.glob(W+'/%s/%s-*.csv'%(k,k)))),ignore_index=True).drop_duplicates(key); d['fair']=k=='bip'; L.append(d[~d.bunt] if k=='bip' else d[d.description=='foul'])
    d=pd.concat(L,ignore_index=True); d=d[d.home_team!='COL'].reset_index(drop=True); R=(d.stand=='R').values; s=np.where(R,-1.,1.); pt=d.pitch_type.fillna('')
    m=pd.DataFrame(dict(y=d.game_year,R=R,mph=d.release_speed,ins=d.plate_x*s,z=d.plate_z,bs=d.bat_speed,aa=d.attack_angle,ad=-d.attack_direction,dep=d.intercept_ball_minus_batter_pos_y_inches,la=d.launch_angle,ev=d.launch_speed,p=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y))*s,fair=d.fair,st=d.strikes))
    m['ff']=pt=='FF'; m['kind']=np.where(pt.isin(['FF','SI','FC']),0,np.where(pt.isin(['CH','FS','FO','SC']),2,1)); m['who']=pd.factorize(d.batter)[0]; m['unit']=m.who*2+R; m['evw']=m.ev; m['gl']=False; m['cl']=m.who; m.to_pickle(p); return m
def U(): # ours: high parks out
    o=ours3(); o=o[~o.high].reset_index(drop=True); t=o.type.round().astype(int); o['kind']=np.where(t.isin([0,1,2]),0,np.where(t.isin([6,7]),2,1)); o['ff']=t==0
    o['unit']=pd.factorize(o.y*1e5+o.who*2+o.R)[0]; o['gl']=o.route<=2; o['cl']=o.y; return o
def full(q): return q[q[['ad','aa','bs','ins','la','ev','dep','mph','z']].notna().all(axis=1)].reset_index(drop=True)
def sides(): return (('MLB',M()),('ours',U()))
def ce(x,c,mlb_): # mean and error: MLB clustered by batter, ours the seasons' spread
    x=np.asarray(x,float); c=np.asarray(c); n=len(x)
    if n<2: return np.nan,np.nan,n
    if mlb_: r=np.bincount(c,x-x.mean()); return x.mean(),np.sqrt((r**2).sum())/n,n
    g=pd.Series(x).groupby(c).mean(); return x.mean(),g.std(ddof=1)/np.sqrt(len(g)),n
def dm(a,g,G): # inside units
    n=np.bincount(g,minlength=G); n=np.maximum(n,1); return np.column_stack([v-(np.bincount(g,v,G)/n)[g] for v in a.T])
def fit(y,X,unit,cl,mlb_): # within-unit least squares; error by batter (MLB) or from each season's own fit (ours)
    X=np.column_stack(X).astype(float); y=np.asarray(y,float); u=pd.factorize(unit)[0]; G=u.max()+1; A=dm(X,u,G); b_=dm(y[:,None],u,G)[:,0]; I=np.linalg.pinv(A.T@A); b=I@(A.T@b_)
    if mlb_: e=b_-A@b; c=pd.factorize(cl)[0]; S=np.column_stack([np.bincount(c,A[:,j]*e) for j in range(A.shape[1])]); return b,np.sqrt(np.diag(I@(S.T@S)@I)),None
    Y=[]
    for s in np.unique(cl): i=cl==s; Y.append(np.linalg.lstsq(A[i],b_[i],rcond=None)[0])
    Y=np.array(Y); return b,Y.std(0,ddof=1)/np.sqrt(len(Y)),Y
pq=lambda x:'%.1f | %.1f %.1f %.1f'%(np.mean(x),*np.percentile(x,[25,75,90])) if len(x) else 'na'
th=lambda n:' THIN' if n<MIN else ''
