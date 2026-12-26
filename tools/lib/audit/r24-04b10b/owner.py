# The owner's choices on MLB: does nibbling pay with a small miss, first-pitch strikes, buried pitches, pitches inside; by fifths of the miss (luck in walks and results left in).   python3 owner.py MLB.pkl RULED_DIR PLACES.json [PAPER.tsv.gz ..]
from lib10b import *; M=armfill(fast(pd.read_pickle(sys.argv[1]))); C=json.load(open(sys.argv[3]))['at']
W=pd.concat(pd.read_csv(p,sep='\t',usecols=['game_pk','at_bat_number','pitch_number','woba_value','woba_denom','estimated_woba_using_speedangle']) for p in glob.glob(sys.argv[2]+'/pitches-*.gz')); W=W[W.woba_denom>0]; W['x']=W.estimated_woba_using_speedangle.fillna(W.woba_value); M=M.merge(W[['game_pk','at_bat_number','pitch_number','x']],on=['game_pk','at_bat_number','pitch_number'],how='left')
R=resid(M); u,v=uv(R); R=R.assign(u=u*u,v=v*v); Y=['y','pitcher']
for c in 'uv': R[c]/=R.groupby('t')[c].transform('mean')
P=R.groupby(Y)[['u','v']].mean(); P['m']=(np.log(P.u)+np.log(P.v))/4; D=M.description; st=D.isin(['called_strike','swinging_strike','swinging_strike_blocked','foul','foul_tip','hit_into_play']); M['i']=np.where(M.same,M.a,-M.a); M['inz']=inz(M).astype(float); M['zx']=M.inz-M.groupby(['t','same','c']).inz.transform('mean')
g=lambda k,v: v[k].groupby([M.y[k],M.pitcher[k]]).mean(); al=M.c>=0; two=M.c.isin([2,12,22]); offp=(M.i.abs()>.83)|(M.z<1.6)|(M.z>3.4); far=np.hypot((M.i.abs()-.83).clip(lower=0),np.maximum(1.6-M.z,M.z-3.4).clip(lower=0))
P['zx'],P['n'],P['x'],P['fp'],P['fz'],P['z0ball']=g(al,M.zx),M.groupby(Y).size(),g(M.x.notna(),M.x),g(M.c==0,st.astype(float)),g(M.c==0,M.inz),0; P['bur']=g(two&offp,(far>1).astype(float)); P['ins']=100*g(al,(M.i>1.2).astype(float)); P['hb']=100*g(M.pa,M.hbp.astype(float)); P['ahead']=100*g(M.c.isin([1,2,12]),(M.i>1.2).astype(float))
P=P[P.n>=600].dropna().astype(float); P['q']=pd.qcut(P.m,5,labels=False); P['int']=P.zx-np.polyval(np.polyfit(P.m,P.zx,1),P.m); print(len(P),'pitcher-seasons; xwOBA allowed by thirds of the miss (small, middle, large) x thirds of zone share off the miss (nibbler, middle, attacker)')
a,b=pd.qcut(P.m,3,labels=False),pd.qcut(P['int'],3,labels=False); print((P.groupby([a,b]).x.mean().unstack()).round(3).to_string(header=False)); X=np.c_[np.ones(len(P)),P.m/P.m.std(),P['int']/P['int'].std(),P.m/P.m.std()*P['int']/P['int'].std()]; be,re,_,_=np.linalg.lstsq(X,P.x,rcond=None); se=np.sqrt(np.diag(np.linalg.inv(X.T@X))*re[0]/(len(P)-4)); print('  xwOBA on miss, attacking, both together (a sd each):',' '.join('%+.4f (%.4f)'%(p,q) for p,q in zip(be[1:],se[1:])))
IDX={(t,q,c):(C[t][0 if q else 1][0][i],C[t][0 if q else 1][1][i]) for t in T for q in (True,False) for i,c in enumerate(CS)}
print('fifths of the miss: miss | first-pitch strike %, in zone % | two strikes off the plate: 1 ft or more off % | inside past 1.2 ft %, the same when ahead | hit batters % ')
for _,q in P.groupby('q'): print('  %+.3f | %.1f %.1f | %.1f | %.2f %.2f | %.2f'%(q.m.mean(),100*q.fp.mean(),100*q.fz.mean(),100*q.bur.mean(),q.ins.mean(),q.ahead.mean(),q.hb.mean()))
from read10b import load
def fif(n,M):
    R=resid(M); u,v=uv(R); R=R.assign(u=u*u,v=v*v)
    for c in 'uv': R[c]/=R.groupby('t')[c].transform('mean')
    P=R.groupby(Y)[['u','v']].mean(); P['m']=(np.log(P.u)+np.log(P.v))/4; q=np.array([IDX[k] for k in zip(M.t,M.same,M.c)]); ca,h=q[:,0],q[:,1]-MID; y=[M.y,M.pitcher]; P['k']=(M.a*ca+(M.z-MID)*h).groupby(y).sum()/pd.Series(ca**2+h**2,index=M.index).groupby(y).sum()
    i=np.where(M.same,M.a,-M.a); far=np.hypot((M.a.abs()-.83).clip(lower=0),np.maximum(1.6-M.z,M.z-3.4).clip(lower=0)); two=M.c.isin([2,12,22])&(far>0); I=inz(M).astype(float); zx=I-I.groupby([M.t,M.same,M.c]).transform('mean')
    P['n']=M.groupby(Y).size(); P['zx']=zx.groupby(y).mean(); P['fz']=100*I[M.c==0].groupby([M.y,M.pitcher]).mean(); P['bur']=100*(far[two]>1).astype(float).groupby([M.y[two],M.pitcher[two]]).mean(); P['ins']=pd.Series(100.*(i>1.2),index=M.index).groupby(y).mean(); P=P[P.n>=600].dropna().astype(float); P['int']=P.zx-np.polyval(np.polyfit(P.m,P.zx,1),P.m)
    w=lambda x:(x-x.mean())/x.std(); X=np.c_[np.ones(len(P)),w(P.m),w(P['int']),w(P.m)*w(P['int'])]; b=np.linalg.lstsq(X,P.k,rcond=None)[0]; e=P.k-X@b; se=np.sqrt(np.diag(np.linalg.inv(X.T@X))*(e@e)/(len(P)-4)); print(n,'distance k on the miss, attacking, both together (a sd each):',' '.join('%+.3f (%.3f)'%t for t in zip(b[1:],se[1:])))
    print('   by fifths of the miss: 0-0 in zone',' '.join('%.1f'%v for v in P.groupby(pd.qcut(P.m,5)).fz.mean()),'| two strikes off the plate, 1 ft or more',' '.join('%.1f'%v for v in P.groupby(pd.qcut(P.m,5)).bur.mean()),'| inside past 1.2 ft',' '.join('%.2f'%v for v in P.groupby(pd.qcut(P.m,5)).ins.mean()))
fif('MLB',M)
for f in sys.argv[4:]: fif(f.split('/')[-1],load(f))
