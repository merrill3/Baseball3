# The price of power across hitters: what a mph of a hitter's own usual bat speed and a sd of climb (MLB: attack angle; ours: Swing Path) go with, side by side; misses also at the same place, type, strikes.   price.py HE.pkl NAME=DIR,.. ..
import sys,json; from swings import *; import homeedge as H; from multiprocessing import Pool
def go(n,D,dirs=()):
    D=D[D.pitch_type.notna()].copy(); D['u']=D.src.astype(str)+'|'+D.batter.astype(str) if dirs else D.batter.astype(str)+'|'+D.y.astype(str); R=D[D.pa]; c=R.groupby('u').size(); c=c.index[c>=300]; R=R[R.u.isin(c)]; S=D[D.swing.eq(1)&D.u.isin(c)].copy(); S['mi']=S.whiff*1.; con=~(R.k|R.ev.str.startswith(('walk','hit_by')))
    st=np.where(S.stand=='R',1,-1); k=S.pitch_type.replace({'KC':'CU'}).astype(str)+'|'+S.strikes.clip(upper=2).astype(int).astype(str)+'|'+pd.Series(np.digitize(S.plate_z,ZB)*10+np.digitize(-S.plate_x*st,XB),index=S.index).astype(str); S['r']=100*(S.mi-S.mi.groupby(k).transform('mean')); t=S.strikes.ge(2)
    Q=pd.concat([R.groupby('u').agg(K=('k',lambda x:100*x.mean()),HR=('ev',lambda x:100*x.eq('home_run').mean()),w=('w',lambda x:1000*x.mean())),(1000*R.w[con]).groupby(R.u[con]).mean().rename('wcon'),(100*S.mi).groupby(S.u).mean().rename('miss'),S.groupby('u').r.mean().rename('miss_same'),S.r[t].groupby(S.u[t]).mean().rename('miss_same2'),S.bat_speed[S.bat_speed>50].groupby(S.u[S.bat_speed>50]).mean().rename('bs'),S.attack_angle[S.bat_speed>50].groupby(S.u[S.bat_speed>50]).mean().rename('aa')],axis=1)
    if dirs: P={d:json.load(open(d+'/players-2027.json'))['players'] for d in dirs}; Q['aa']=[(P[u.rsplit('|',1)[0]].get('p'+u.rsplit('|',1)[1]) or {}).get('tendencies',{}).get('swingPath',np.nan) for u in Q.index]
    Q=Q.dropna(); x=(Q.aa-Q.aa.mean())/Q.aa.std(); A=np.c_[Q.bs-Q.bs.mean(),x,np.ones(len(Q))]; r=[]
    for v in ('miss','miss_same','miss_same2','K','HR','wcon','w'): b,res,*_=np.linalg.lstsq(A,Q[v],rcond=None); se=np.sqrt(res[0]/(len(Q)-3)*np.diag(np.linalg.inv(A.T@A))); r.append('%s %+.2f±%.2f, %+.2f±%.2f'%(v,b[0],se[0],b[1],se[1]))
    print('%-6s %d hitters, bat speed sd %.2f | a mph, a sd of climb: '%(n,len(Q),Q.bs.std())+' | '.join(r))
if __name__=='__main__':
    go('MLB',pd.read_pickle(sys.argv[1]))
    for a in sys.argv[2:]:
        n,x=a.split('=')
        with Pool(4) as P: go(n,pd.concat(P.map(H.one,[p for d in x.split(',') for p in sorted(glob.glob(d+'/pitches-*'))])),x.split(','))
