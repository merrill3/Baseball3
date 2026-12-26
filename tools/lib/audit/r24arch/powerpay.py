# What does a mph of bat speed bring: between hitters, and for ONE hitter (year to year, halves crossed, attack angle held)? (state.md 528a)   python3 -I powerpay.py HE.pkl
import pandas as pd,numpy as np,sys
M=pd.read_pickle(sys.argv[1]); M['g']=pd.factorize(M.game_pk)[0]%2; S=M[M.swing.eq(1)&(M.bat_speed>50)]; R=M[M.pa].copy(); ev=R.ev.astype(str); R['K']=100.*R.k; R['HR']=100.*ev.eq('home_run'); R['w']=1000.*R.w.astype(float); con=~(R.k|ev.str.startswith(('walk','hit_by'))); R['wc']=R.w.where(con); R['EV']=R.launch_speed.where(con); R['hh']=100.*(R.launch_speed>=95).where(con&R.launch_speed.notna()); R['LA']=R.launch_angle.where(con); R['fly']=100.*R.launch_angle.between(20,45).where(con&R.launch_angle.notna())
R['sq']=(100.*(R.launch_speed.astype(float)/(1.23*R.bat_speed.astype(float)+.2116*.92*R.release_speed.astype(float))>=.8)).where(con&R.launch_speed.notna()&R.bat_speed.gt(50))
V=['sq','K','HR','w','wc','EV','hh','LA','fly']; k=['batter','y','g']; Q=pd.concat([R.groupby(k)[V].mean(),S.groupby(k).agg(b=('bat_speed','mean'),a=('attack_angle','mean'))],axis=1); n=R.groupby(['batter','y']).size()
def fit(d):
    C=lambda x,y:((d[x+'0']*d[y+'1']).mean()+(d[x+'1']*d[y+'0']).mean())/2; G=[[C('b','b'),C('b','a')],[C('a','b'),C('a','a')]]; return np.array([[C('b',v)/C('b','b'),*np.linalg.solve(G,[C('b',v),C('a',v)])] for v in V])
def show(l,d):
    r=np.random.default_rng(4); B=np.array([fit(d.iloc[r.integers(0,len(d),len(d))]) for _ in range(200)]).std(axis=0); x=fit(d); print('%s (%d)'%(l,len(d))); [print('   %-4s a mph %+.2f +- %.2f | angle held: a mph %+.2f +- %.2f, a degree %+.2f +- %.2f'%(v,x[i,0],B[i,0],x[i,1],B[i,1],x[i,2],B[i,2])) for i,v in enumerate(V)]
W=Q.unstack(); W.columns=[v+str(g) for v,g in W.columns]; W=W.astype(float); A=W[W.index.isin(n.index[n>=300])].dropna(); show('MLB between hitters, 300+ PA',A-A.groupby('y').transform('mean'))
for m in (300,150):
    P=W[W.index.isin(n.index[n>=m])].dropna().reset_index(); j=P.merge(P.assign(y=P.y-1),on=['batter','y'],suffixes=('','_n')); D=pd.DataFrame({c:j[c+'_n']-j[c] for c in W.columns}); D=D-D.groupby(j.y).transform('mean'); show('MLB one hitter, year to year, %d+ PA both'%m,D)
