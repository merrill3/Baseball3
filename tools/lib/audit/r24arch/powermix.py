# Our homers and damage a mph: is it what speed does (other ratings held), or what comes along with speed in the players we create? (state.md 528a)   python3 -I powermix.py HE.pkl NAME=DIR,DIR ..
import pandas as pd,numpy as np,sys,os,glob,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from multiprocessing import Pool; import homeedge as H
V=['K','HR','w','wc','EV','hh','LA','fly','sq','hrf']; RT=['contact','barrel','vision','discipline']
def tab(D,ours=()):
    D['u']=(D.src.astype(str) if ours else D.y.astype(str))+'|'+D.batter.astype(str); R=D[D.pa].copy(); ev=R.ev.astype(str); c=R.groupby('u').size(); c=c.index[c>=300]; R=R[R.u.isin(c)]; ev=ev[R.index]; con=~(R.k|ev.str.startswith(('walk','hit_by'))); hr=ev.eq('home_run')
    X=pd.DataFrame({'u':R.u,'K':100.*R.k,'HR':100.*hr,'w':1000.*R.w.astype(float)}); X['wc']=X.w.where(con); X['EV']=R.launch_speed.where(con).astype(float); X['hh']=(100.*(X.EV>=95)).where(X.EV.notna()); X['LA']=R.launch_angle.where(con).astype(float); X['fly']=(100.*X.LA.between(20,45)).where(X.LA.notna()); mx=1.23*R.bat_speed.astype(float)+.2116*R.release_speed.astype(float)*.92 if 'release_speed' in R else np.nan
    X['sq']=(100.*(X.EV/mx>=.8)).where(X.EV.notna()&R.bat_speed.gt(50)); X['hrf']=X.HR.where(X.LA.between(20,45)&(X.EV>=95)); Q=X.groupby('u')[V].mean(); s=D[D.swing.eq(1)&(D.bat_speed>50)&D.u.isin(c)]; Q['b']=s.groupby('u').bat_speed.mean().astype(float); Q['y']=[i.split('|')[0] for i in Q.index]
    if ours:
        P={d:json.load(open(d+'/players-2027.json'))['players'] for d in ours}
        for r in RT+['rawPower']: Q[r]=[(P[u.rsplit('|',1)[0]].get('p'+u.rsplit('|',1)[1]) or {}).get('ratings',{}).get(r,np.nan) for u in Q.index]
        Q['path']=[(P[u.rsplit('|',1)[0]].get('p'+u.rsplit('|',1)[1]) or {}).get('tendencies',{}).get('swingPath',np.nan) for u in Q.index]
    else: Q['path']=s.groupby('u').attack_angle.mean().astype(float)
    Q=Q.dropna(); return Q
def reg(Q,cols):
    A=np.c_[[Q[c]-Q[c].mean() for c in cols]].T; A=np.c_[A,np.ones(len(Q))]; o={}
    for v in V: b,res,*_=np.linalg.lstsq(A,Q[v],rcond=None); o[v]=(b[0],(res[0]/(len(Q)-A.shape[1])*np.linalg.inv(A.T@A)[0,0])**.5)
    return o
def line(l,o): print('  %-44s'%l+' '.join('%s %+.2f±%.2f'%(v,*o[v]) for v in V))
if __name__=='__main__':
    q=tab(pd.read_pickle(sys.argv[1])); print('a mph of usual bat speed brings, points (EV mph, LA degrees; sq = squared up of balls in play; hrf = homers on hard flies)'); print('MLB',len(q)); line('alone',reg(q,['b'])); line('attack angle held',reg(q,['b','path']))
    for a in sys.argv[2:]:
        n,x=a.split('='); ds=x.split(',')
        with Pool(4) as p: q=tab(pd.concat(p.map(H.one,[f for d in ds for f in sorted(glob.glob(d+'/pitches-*'))]),ignore_index=True),ds)
        print(n,len(q),'| Raw Power points a mph %.1f'%(np.polyfit(q.b,q.rawPower,1)[0])); line('alone',reg(q,['b'])); line('path held',reg(q,['b','path'])); line('path and all other ratings held',reg(q,['b','path']+RT)); print('   ratings a mph (points):',' '.join('%s %+.2f (r %+.2f)'%(r,np.polyfit(q.b,q[r],1)[0],np.corrcoef(q.b,q[r])[0,1]) for r in RT+['path']))
