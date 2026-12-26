# The outside answer on the walk spread, tested: by role, short stints, three-ball aim, one pitch type (state.md 526d).   python3 -I walktests.py HE.pkl DIR,DIR
import pandas as pd,numpy as np,glob,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from multiprocessing import Pool; import homeedge as H, walkspread as W; from walkparts import cov
def ts(e,c='w'): return 100*max(0,e[c].var()-(e[c]*(1-e[c])/e.n).mean())**.5
def se(e,c='w'): r=np.random.default_rng(1); return np.std([ts(e.iloc[r.integers(0,len(e),len(e))],c) for _ in range(200)])
if __name__=='__main__':
    with Pool(4) as P: O=W.prep(pd.concat(P.map(H.one,[p for x in sys.argv[2].split(',') for p in sorted(glob.glob(x+'/pitches-*'))])))
    M=W.prep(pd.read_pickle(sys.argv[1])); s=lambda D:pd.cut(D.c%3,[-1,0,1,2],labels=False)
    for D in (M,O): D['b']=D.description.isin(['ball','blocked_ball','hit_by_pitch'])*100.
    ball=M.groupby([s(M),'cell']).b.mean()
    for n,D in (('MLB',M),('ours',O)):
        print('=====',n); D=D.reset_index(drop=True); D['ww']=D.ev.eq('walk')*1.; D['kk']=D.k*1.; f=D.sort_values(['game_pk','at_bat_number','pitch_number']).groupby(['game_pk','inning_topbot']).pitcher.first().rename('fp'); D=D.join(f,on=['game_pk','inning_topbot']); D['sp']=(D.fp==D.pitcher)*1.; D['xb']=ball.reindex(pd.MultiIndex.from_arrays([D.c%3,D.cell])).values; D=D[D.xb.notna()].copy(); D['v']=D.xb-D.groupby(['t','same','c'])['xb'].transform('mean')
        R=D[D.pa].sort_values(['game_date','game_pk','at_bat_number']); U=R.groupby('u').agg(n=('ww','size'),w=('ww','mean'),k=('kk','mean'),sp=('sp','mean')); U['role']=np.where(U.sp>=.8,'SP',np.where(U.sp<=.2,'RP','both'))
        print('1 walks: mean, true sd +- se (n), strikeouts true sd; tie of walks with strikeouts'); 
        for r in ('SP','RP'):
            for a,b in ((30,100),(100,200),(200,350),(350,500),(500,9999)):
                e=U[(U.role==r)&(U.n>=a)&(U.n<b)]
                if len(e)>25: h=D[D.u.isin(e.index)].groupby(['u','g']).b.mean().unstack().dropna(); print('  %s %d-%d: %.1f, %.2f +- %.2f (%d), K %.2f, balls %.2f, tie %.2f'%(r,a,b,100*e.w.mean(),ts(e),se(e),len(e),ts(e,'k'),max(0,np.cov(h[0],h[1])[0,1])**.5,e.w.corr(e.k)))
        # short stints: consecutive blocks of 60 batters of the 500+ pitchers; the same with 60 batters picked at random
        big=R[R.u.isin(U.index[U.n>=500])].copy(); big['i']=big.groupby('u').cumcount(); big['m']=big.groupby('u').u.transform('size'); k=big[big.i<(big.m//60)*60].copy(); k['bl']=k.i//60; q=k.groupby(['u','bl']).ww.mean().unstack(); rr=[]
        for c in q: x=q[c].dropna(); rr+= [x.var()*1e4-(x.mean()*(1-x.mean())/60*1e4)] if len(x)>100 else []
        print('2 true sd of walks in one block of 60 batters in a row, 500+ pitchers: %.2f; whole season %.2f'%(max(0,np.mean(rr))**.5,ts(U[U.n>=500])))
        if n=='MLB':
            V=U.reset_index(); V[['p','y']]=V.u.str.split('|',expand=True); V['y']=V.y.astype(int); bigp=V[(V.n>=500)]; sh=V[(V.n>=30)&(V.n<150)&V.p.isin(bigp.p)]; e=bigp.groupby('p').w.mean(); print('  500+ pitchers in a short season of theirs (30 to 150): n %d, walks %.1f, true sd %.2f +- %.2f; the same pitchers\' 500+ seasons: %.1f, %.2f'%(len(sh),100*sh.w.mean(),ts(sh),se(sh),100*bigp[bigp.p.isin(sh.p)].w.mean(),ts(bigp[bigp.p.isin(sh.p)])))
            nx=V.merge(V.assign(y=V.y+1)[['p','y','n','w']],on=['p','y'],how='left',suffixes=('','0')); 
            for r in ('SP',): e=nx[(nx.n>=500)&(nx.role==r)]; print('  starters 500+: %d had 200+ batters the year before'%(e.n0>=200).sum())
        # three balls: distance from the middle, fastballs, speed, by first-pitch wildness (even games sort, odd games read), starters 500+
        D['far']=np.hypot(D.plate_x,D.plate_z-2.5); D['fb']=D.t.isin(['FF','SI','FC'])*100.; D['cg']=np.where(D.c>=9,'3 balls',np.where(D.c%3==2,'2 strikes',np.where(D.c==0,'first pitch',np.where(D.c.isin([3,6,7]),'behind','even, 0-1'))))
        X=D[D.u.isin(U.index[(U.n>=(500 if n=='MLB' else 400))&(U.role=='SP')])]; h=X[(X.g==0)&(X.cg=='first pitch')].groupby('u').v.mean(); t3=pd.qcut(h,3,labels=False); o=X[X.g==1].copy(); o['th']=o.u.map(t3); o=o[o.th.notna()]; 
        T=o.groupby(['th','cg'])[['far','fb','b','v']].mean(); sp=o[o.t=='FF'].groupby(['th','cg']).release_speed.mean(); print('3 starters by first-pitch wildness, sharp/middle/wild: '+' | '.join('%s: far %s, fastballs %s, balls by place %s, FF mph %s'%(c,'/'.join('%.3f'%T.far[i,c] for i in range(3)),'/'.join('%.0f'%T.fb[i,c] for i in range(3)),'/'.join('%+.1f'%T.v[i,c] for i in range(3)),'/'.join('%.1f'%sp[i,c] for i in range(3))) for c in ('first pitch','3 balls','2 strikes')))
        L=['first pitch','behind','even, 0-1','2 strikes','3 balls']; al=D[D.u.isin(U.index[U.n>=150])]
        for nm,Q in (('all types',al),('four-seamers only',al[al.t=='FF']),('fastballs',al[al.fb>0]),('breaking only',al[al.t.isin(['SL','ST','CU'])])):
            p={a:Q[Q.cg==a] for a in L}; v={a:cov(Q,p[a],p[a],20)[0] for a in L}; tie=lambda a,b:cov(Q,p[a],p[b],20)[0]/(v[a]*v[b])**.5; print('4 ties,',nm+':',' '.join('%s~%s %.2f'%(a,b,tie(a,b)) for a,b in (('first pitch','2 strikes'),('first pitch','3 balls'),('first pitch','even, 0-1'),('even, 0-1','2 strikes'),('2 strikes','3 balls'))),'| sd',' '.join('%.1f'%v[a]**.5 for a in L))
        B=D[D.u.isin(U.index[U.n>=500])]; w=np.array([.26,.18,.23,.25,.08]); C=np.array([[cov(B,B[B.cg==a],B[B.cg==b],20)[0] for b in L] for a in L]); globals()['C'+n]=C; print('5 500+ batters: sd by count',' '.join('%.2f'%x for x in np.sqrt(np.diag(C))),'| all, from the parts %.2f'%(w@C@w)**.5,'| ties first~2s %.2f first~3b %.2f'%(C[0,3]/(C[0,0]*C[3,3])**.5,C[0,4]/(C[0,0]*C[4,4])**.5))
    d=lambda C:np.sqrt(np.diag(C)); r=lambda C:C/np.outer(d(C),d(C)); mix=lambda a,b:(w@(r(b)*np.outer(d(a),d(a)))@w)**.5; print('ours with MLB\'s ties %.2f; ours with MLB\'s spreads %.2f; ours %.2f; MLB %.2f'%(mix(Cours,CMLB),mix(CMLB,Cours),(w@Cours@w)**.5,(w@CMLB@w)**.5))
