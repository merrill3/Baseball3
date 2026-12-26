# An outside reader's tests on high slow pitches and on how low breaking balls are thrown, MLB 2025 and 2026 beside our seasons (state.md 520j).   python3 -I sptests.py CACHE.pkl DIR..
import pandas as pd,numpy as np,glob,sys,os,warnings; from multiprocessing import Pool; warnings.filterwarnings('ignore')
C='pitcher batter pitch_type plate_x plate_z swing whiff bunt strikes balls stand p_throws release_speed vx0 vy0 vz0 ay az arm_angle release_pos_z sz_top sz_bot description delta_run_exp estimated_woba_using_speedangle inplay'.split(); S='pitch_type stand p_throws description'.split(); T=['FF','SL','ST','CU','CH']
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False)
    for c in C:
        if c not in S: d[c]=pd.to_numeric(d[c],errors='coerce').astype('float32')
    d['t']=d.pitch_type.replace({'KC':'CU','CS':'CU'}); d['y']=os.path.basename(p)[8:12]; return d[(d.bunt!=1)&d.plate_z.notna()&d.t.isin(T)&(d.strikes<3)&(d.balls<4)]
if __name__=='__main__':
    if not os.path.exists(sys.argv[1]):
        with Pool(4) as P: pd.concat(P.map(one,[p for y in (2025,2026) for p in glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)])).reset_index(drop=True).to_pickle(sys.argv[1]); pd.concat(P.map(one,[p for x in sys.argv[2:] for p in glob.glob(x+'/pitches-*')])).reset_index(drop=True).to_pickle(sys.argv[1]+'.us')
    M=pd.read_pickle(sys.argv[1]); O=pd.read_pickle(sys.argv[1]+'.us'); vy=M.vy0.astype(float); ay=M.ay.astype(float); az=M.az.astype(float)
    t=lambda yd:(-vy-np.sqrt(vy*vy-2*ay*(50-yd)))/ay
    tp,t29=t(17/12),t(29); M['z29']=M.plate_z-(M.vz0*(tp-t29)+.5*az*(tp*tp-t29*t29)); M['f']=-.5*az*(tp-t29)**2; M['f']-=M[M.t=='FF'].f.mean(); M['heart']=M.plate_x.abs()<.5; H=M.plate_z.between(3,3.5)
    print('1. HIGH pitches (3-3.5 ft, within .5 ft of the middle): swing % by quarter of late drop, 0 strikes then 1 strike, flat to steep; height at 29 ft; [same by quarter of speed, slow to fast]')
    for ty in T:
        q=M[H&M.heart&(M.t==ty)].copy(); q['k']=pd.qcut(q.f,4,labels=False); q['v']=pd.qcut(q.release_speed,4,labels=False); r=lambda c,k:[round(100*x,1) for x in q[q.strikes==k].groupby(c).swing.mean()]; n=(q.strikes==0).sum()
        print('  ',ty,'n0 %d'%n,r('k',0),r('k',1),'z29',q.groupby('k').z29.mean().round(2).tolist(),'f',q.groupby('k').f.mean().round(2).tolist(),'| speed',r('v',0),r('v',1)); w=q[q.strikes==0]; X=np.c_[np.ones(len(w)),w.f-w.f.mean(),w.release_speed-w.release_speed.mean(),w.plate_z-3.25]; b=np.linalg.lstsq(X,w.swing.values,rcond=None)[0]; e=np.sqrt(np.diag(np.linalg.inv(X.T@X))*.2); print('       swing %% a foot more drop %.0f (+-%.0f), a mph faster %.1f (+-%.1f)'%(100*b[1],100*e[1],100*b[2],100*e[2]))
    print('   centre of swings (0 strikes, heart) on height at the plate, and at 29 ft:',{ty:(round(q.plate_z.mean(),2),round(q.z29.mean(),2)) for ty in T for q in [M[(M.t==ty)&(M.strikes==0)&(M.swing==1)&M.heart]]})
    print('   within the horizontal heart only: swing % at 3-3.5 ft by strikes, MLB / ours; share of 3-3.5 ft pitches in the heart MLB / ours')
    for ty in T: f=lambda D:[round(100*D[(D.t==ty)&D.plate_z.between(3,3.5)&(D.plate_x.abs()<.5)&(D.strikes==k)].swing.mean(),1) for k in range(3)]; g=lambda D:round(100*(D[(D.t==ty)&D.plate_z.between(3,3.5)].plate_x.abs()<.5).mean(),1); print('  ',ty,f(M),f(O),'|',g(M),g(O))
    print('2. by exact count, 3-3.5 ft heart: swing % MLB / ours')
    for ty in T: print('  ',ty,' '.join('%d-%d %.0f/%.0f'%(b,s,*[100*D[(D.t==ty)&D.plate_z.between(3,3.5)&(D.plate_x.abs()<.5)&(D.balls==b)&(D.strikes==s)].swing.mean() for D in (M,O)]) for b,s in ((0,0),(1,0),(2,0),(3,0),(3,1),(0,1),(1,1),(0,2),(1,2),(2,2),(3,2))))
    print('   worth of a swing and of a take, runs for the batter per 100 (0 strikes | 1 strike), xwoba on balls in play, called strikes per take: by height, heart')
    for ty in T:
        for lo in (1,1.5,2,2.5,3): q=M[(M.t==ty)&M.heart&M.plate_z.between(lo,lo+.5)]; v=lambda k,s:100*q[(q.strikes==k)&(q.swing==s)].delta_run_exp.mean(); tk=q[q.swing==0]; print('   %s %.1f  swing %+.1f take %+.1f | swing %+.1f take %+.1f | xwoba %.3f | called %.2f'%(ty,lo,v(0,1),v(0,0),v(1,1),v(1,0),q[q.inplay==1].estimated_woba_using_speedangle.mean(),(tk.description=='called_strike').mean()))
    print('3. one pitcher, one count: mean height less his 0-0, sd up-down and across, skew, share under 1.5; MLB then ours (pitcher-type-counts with 25+)')
    for n,D in (('MLB',M),('ours',O)):
        for ty in T:
            q=D[(D.t==ty)].copy(); q['c']=q.balls.astype(int)*10+q.strikes.astype(int); g=q.groupby(['y','pitcher','c']); a=g.agg(n=('plate_z','size'),z=('plate_z','mean'),vz=('plate_z','var'),vx=('plate_x','var'),lo=('plate_z',lambda x:(x<1.5).mean())).reset_index(); q['r']=((q.plate_z-g.plate_z.transform('mean'))/g.plate_z.transform('std')); q['m']=g.plate_z.transform('size'); base=a[a.c==0][['y','pitcher','z']].rename(columns={'z':'z0'}); a=a.merge(base,on=['y','pitcher']); a=a[a.n>=25]; w=lambda x,c:np.average(x[c],weights=x.n)
            print('  ',n,ty,' '.join('%s dz %+.2f sd %.2f x %.2f <1.5 %.0f skew %+.2f |'%('%d-%d'%(c//10,c%10),w(x,'z')-w(x,'z0'),np.sqrt(np.average(x.vz,weights=x.n-1)),np.sqrt(np.average(x.vx,weights=x.n-1)),100*w(x,'lo'),(q[(q.c==c)&(q.m>=25)].r**3).mean()) for c in (0,1,11,2,12,10,20) for x in [a[a.c==c]] if len(x)>9))
    print('   tilt of the miss: corr(toward the arm side, height) one pitcher, one count, by arm angle (MLB)')
    q=M.copy(); q['arm']=np.where(q.p_throws=='R',-q.plate_x,q.plate_x); g=q.groupby(['y','pitcher','t','balls','strikes']); q['a']=q.arm-g.arm.transform('mean'); q['z']=q.plate_z-g.plate_z.transform('mean'); q=q[g.arm.transform('size')>=25]
    for ty in T: print('  ',ty,[(lo,round(np.corrcoef(u.a,u.z)[0,1],2),round(u.z.std(),2),round(u.a.std(),2)) for lo,hi in ((-90,25),(25,40),(40,50),(50,90)) for u in [q[(q.t==ty)&q.arm_angle.between(lo,hi)]] if len(u)>999])
