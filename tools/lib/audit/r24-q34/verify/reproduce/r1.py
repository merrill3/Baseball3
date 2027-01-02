# Verifier (code and reproduction lens) for state.md 732b / test34.py.  python3 -I r1.py > out1.txt
# Prints counts and fitted numbers only. Ids are used as grouping keys, never printed.
import glob, sys, numpy as np, pandas as pd, warnings; warnings.simplefilter('ignore')
C=['launch_speed','launch_angle','hc_x','hc_y','stand','hit_distance_sc','attack_angle','swing_path_tilt','attack_direction','home_team','events',
   'batter','game_pk','at_bat_number','pitch_number','plate_x','plate_z','bb_type','game_type','p_throws']
d=[]
for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
    x=pd.read_csv(f,usecols=C,low_memory=False); x['y']=int(f.split('bip-')[1][:4]); d.append(x)
d=pd.concat(d,ignore_index=True); n0=len(d)
print('rows read',n0,'| duplicated (game,at bat,pitch) rows',int(d.duplicated(['game_pk','at_bat_number','pitch_number']).sum()),'| game types',d.game_type.value_counts().to_dict())
print('missing: hc_x',int(d.hc_x.isna().sum()),'hc_y',int(d.hc_y.isna().sum()),'hc_x present but hc_y missing',int((d.hc_x.notna()&d.hc_y.isna()).sum()),'| stand values',d.stand.value_counts(dropna=False).to_dict(),'| home_team missing',int(d.home_team.isna().sum()))
d=d[(d.home_team!='COL')&d.launch_speed.notna()&d.launch_angle.notna()&d.hc_x.notna()&d.hit_distance_sc.notna()]
d['praw']=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y))
d['p']=d.praw*np.where(d.stand=='R',-1,1)
# sign check of p without trusting the formula: share of each hand's ground balls (launch<0) with praw<0 (left side). Right-handed batters pull grounders to the left side.
g=d[d.launch_angle<0]
for s in 'RL': print('sign check: bats %s, grounders with raw angle < 0 (third-base side): %.3f ; mean p (pull plus) %+.1f'%(s,(g[g.stand==s].praw<0).mean(),g[g.stand==s].p.mean()))
n1=len(d); d=d[d.p.abs()<=45].copy(); print('kept',len(d),'dropped for |p|>45:',n1-len(d))
hi=(d.launch_angle>=30)&(d.launch_angle<46)&(d.launch_speed>=88)
print('cell launch 30-45, 88 up: balls',int(hi.sum()),'with tilt',int((hi&d.swing_path_tilt.notna()).sum()),'with tilt and climb',int((hi&d.swing_path_tilt.notna()&d.attack_angle.notna()).sum()),
      '| bb_type',d[hi].bb_type.value_counts().to_dict())
m=d[hi]; print('share without tilt by year',{int(k):round(float(v),3) for k,v in m.swing_path_tilt.isna().groupby(m.y).mean().items()},
               '| carry of balls without tilt less with tilt, raw mean %.1f ft'%(m[m.swing_path_tilt.isna()].hit_distance_sc.mean()-m[m.swing_path_tilt.notna()].hit_distance_sc.mean()))
SIDE=[(-45,-30),(-30,-15),(-15,0),(0,15),(15,30),(30,45.01)]
rng=np.random.default_rng(34)

def design(x,extra=(),yr=True):
    v=(x.launch_speed-97)/10; l=(x.launch_angle-35)/10
    X=[np.ones(len(x)),v,v*v,l,l*l,v*l,(x.p-x.p.mean())/10]
    if yr: X+=[(x.y==2025)*1.,(x.y==2026)*1.]
    X+=[(x.attack_angle-x.attack_angle.mean())/10,(x.swing_path_tilt-x.swing_path_tilt.mean())/10]; kt=len(X)-1
    X+=[np.asarray(e,float) for e in extra]
    return np.column_stack(X).astype(float),kt

def ols(X,y,w=None):
    if w is None: return np.linalg.lstsq(X,y,rcond=None)[0]
    sw=np.sqrt(w); return np.linalg.lstsq(X*sw[:,None],y*sw,rcond=None)[0]

def ses(X,y,kt,keys):
    """classical, heteroskedastic (HC1), and cluster sandwich errors for column kt; keys = dict name->cluster array"""
    n,k=X.shape; b=ols(X,y); e=y-X@b; XtXi=np.linalg.inv(X.T@X)
    out={'classical':np.sqrt(e@e/(n-k)*XtXi[kt,kt])}
    S=(X*e[:,None]); out['hc1']=np.sqrt((XtXi@(S.T@S)@XtXi)[kt,kt]*n/(n-k))
    for nm,key in keys.items():
        u,inv=np.unique(key,return_inverse=True); G=len(u); Sg=np.zeros((G,k)); np.add.at(Sg,inv,S)
        out[nm]=np.sqrt((XtXi@(Sg.T@Sg)@XtXi)[kt,kt]*G/(G-1)*(n-1)/(n-k))
    return b[kt],out

def boot(X,y,kt,key,B=400):
    u,inv=np.unique(key,return_inverse=True); G=len(u); o=[]
    for _ in range(B):
        w=np.bincount(rng.integers(0,G,G),minlength=G)[inv].astype(float); o.append(ols(X,y,w)[kt])
    return float(np.std(o,ddof=1))

print('\n1. The fit of A2 again (same model), tilt per 10 degrees, with five errors: classical (what test34 printed), heteroskedastic, cluster by batter, cluster by game, and a bootstrap that redraws batters / games (400 draws)')
for a,b_ in SIDE:
    x=d[hi&(d.p>=a)&(d.p<b_)].dropna(subset=['attack_angle','swing_path_tilt']); X,kt=design(x); y=x.hit_distance_sc.values.astype(float)
    b,s=ses(X,y,kt,{'batter':x.batter.values,'game':x.game_pk.values})
    print('  %4d/%-4d balls %5d batters %4d games %4d | tilt %+5.2f | classical %.2f hc1 %.2f by batter %.2f by game %.2f | boot batter %.2f boot game %.2f'%(a,b_,len(x),x.batter.nunique(),x.game_pk.nunique(),b,s['classical'],s['hc1'],s['batter'],s['game'],boot(X,y,kt,x.batter.values),boot(X,y,kt,x.game_pk.values)))

print('\n2. The fit by year (no year terms) with the by-batter error; then the spread (sd) of the three yearly numbers')
for a,b_ in SIDE:
    o=[]
    for yy in (2024,2025,2026):
        x=d[hi&(d.p>=a)&(d.p<b_)&(d.y==yy)].dropna(subset=['attack_angle','swing_path_tilt']); X,kt=design(x,yr=False); y=x.hit_distance_sc.values.astype(float)
        b,s=ses(X,y,kt,{'batter':x.batter.values}); o.append((b,s['batter']))
    print('  %4d/%-4d '%(a,b_),' | '.join('%+5.2f (%.2f)'%t for t in o),'| sd of the three %.2f'%np.std([t[0] for t in o],ddof=1))

print('\n3. Does the tilt row survive other controls? tilt per 10 degrees (by-batter error). a: as A2; b: + pitch height and side (plate_z, plate_x toward the batter, squares); c: + a term for each batter (within-batter only); d: b and c together; e: batter means only (between batters: each ball gets its batter\'s mean tilt, own tilt left out)')
for a,b_ in SIDE:
    x=d[hi&(d.p>=a)&(d.p<b_)].dropna(subset=['attack_angle','swing_path_tilt','plate_x','plate_z']).copy(); y=x.hit_distance_sc.values.astype(float)
    px=(x.plate_x*np.where(x.stand=='R',-1,1)).values; pz=x.plate_z.values; px=px-px.mean(); pz=pz-pz.mean()
    o=[]
    X,kt=design(x); b,s=ses(X,y,kt,{'batter':x.batter.values}); o.append((b,s['batter']))
    Xb,kt=design(x,extra=[pz,px,pz*pz,px*px,pz*px]); b,s=ses(Xb,y,kt,{'batter':x.batter.values}); o.append((b,s['batter']))
    # batter fixed effects by within-transform
    u,inv=np.unique(x.batter.values,return_inverse=True); cnt=np.bincount(inv)
    def within(M):
        M=np.asarray(M,float);
        if M.ndim==1: return M-(np.bincount(inv,M)/cnt)[inv]
        return np.column_stack([M[:,j]-(np.bincount(inv,M[:,j])/cnt)[inv] for j in range(M.shape[1])])
    for XX in (X,Xb):
        W=within(XX[:,1:]); yw=within(y); b,s=ses(W,yw,kt-1,{'batter':x.batter.values}); o.append((b,s['batter']))
    # between: batter mean tilt over ALL the batter's tracked swings on balls in play in the table (not just this cell)
    bm=d.groupby('batter').swing_path_tilt.mean(); t=x.batter.map(bm).values; Xe=X.copy(); Xe[:,kt]=(t-t.mean())/10; b,s=ses(Xe,y,kt,{'batter':x.batter.values}); o.append((b,s['batter']))
    print('  %4d/%-4d balls %5d | '%(a,b_,len(x)),' | '.join('%s %+5.2f (%.2f)'%(nm,t[0],t[1]) for nm,t in zip('abcde',o)),'| corr tilt,plate_z %+.2f; sd tilt within batter %.1f, of batter means %.1f'%(np.corrcoef(x.swing_path_tilt,x.plate_z)[0,1],within(x.swing_path_tilt.values).std(),t.std()))
