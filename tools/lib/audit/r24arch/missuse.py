# Against catchers' targets: do MLB's regulars miss, and aim, more alike than its fringe? True spreads between pitchers by pitches thrown (state.md 526d).   python3 -I missuse.py OC.pkl
import pandas as pd,numpy as np,sys
D=pd.read_pickle(sys.argv[1]); D=D[D.t.isin(['FF','SI','FC','SL','ST','CU','CH','FS'])&D.inferred_x_in.notna()&D.px.notna()].copy(); D['s2']=D.strikes.clip(upper=2); D['same']=D.stand==D.p_throws; D['u']=D.pitcher.astype(str)+'|'+D.y.astype(str); D['g']=pd.factorize(D.game_pk)[0]%2
D['tx']=D.fx; D['tz']=D.fz; D['mx']=D.px-D.fx; D['mz']=D.pz-D.fz; D['miss']=np.hypot(D.mx,D.mz); D=D[D.miss<4].copy(); print('check, median of inferred target in inches/12: %.2f %.2f'%((D.inferred_x_in/12).abs().median(),(D.inferred_z_in/12).median())); print('median miss, ft %.2f; median target: side %.2f, height %.2f'%(D.miss.median(),D.tx.abs().median(),D.tz.median()))
bx=lambda x,z:pd.cut(z,np.r_[-9,np.arange(.2,4.9,.3),12],labels=False)*100+pd.cut(x.abs(),np.r_[-1,np.arange(.2,2.5,.2),12],labels=False)
D['ball']=1/(1+np.exp(-np.maximum((D.px.abs()-.88)/.07,np.maximum((1.5-D.pz)/.07,(D.pz-3.45)/.08)).clip(-30,30)))*100
D['tc']=bx(D.tx,D.tz); D['aimb']=D.groupby(['s2','tc']).ball.transform('mean') # what an average pitcher's miss would make of this target
D['size']=D.miss; k=['t','same','balls','strikes']
for v in ('ball','aimb','size'): D[v+'0']=D[v]-D.groupby(k)[v].transform('mean')
D['rest0']=D.ball0-D.aimb0; n=D.groupby('u').size()
def C(q,a,b): A,B=(q.groupby(['u','g'])[x].mean().unstack().dropna() for x in (a,b)); return (np.cov(A[0],B[1])[0,1]+np.cov(A[1],B[0])[0,1])/2
for a,b in ((150,500),(500,1000),(1000,1600),(1600,9999)):
    q=D[D.u.isin(n[(n>=a)&(n<b)].index)]; s=lambda x:max(0,C(q,x,x))**.5; m=s('size0'); print('%d-%d pitches, %d pitchers | off the zone: true sd %.2f; from where they aim %.2f; from how they miss %.2f; tie of the two %.2f | miss size %.3f ft, sd %.3f (%.1f %%); tie of miss size with aim %.2f'%(a,b,q.u.nunique(),s('ball0'),s('aimb0'),s('rest0'),C(q,'aimb0','rest0')/max(1e-9,s('aimb0')*s('rest0')),q['size'].mean(),m,100*m/q['size'].mean(),C(q,'size0','aimb0')/max(1e-9,m*s('aimb0'))))
