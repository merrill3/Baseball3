# What a steeper swing costs MLB's hitters, by pitch height and type (state.md 496c). python3 -I uppercut.py
import pandas as pd,numpy as np,glob
num='game_pk batter plate_x plate_z sz_top sz_bot release_speed bat_speed attack_angle swing_path_tilt launch_angle launch_speed swing whiff foul inplay contact bunt strikes'.split(); L=[]
for y in (2024,2025,2026):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=num+['pitch_type','stand'],low_memory=False) for f in glob.glob(f'/root/b3-audit/cache/pitches-{y}-*.tsv.gz')],ignore_index=True)
    for c in num: d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    d=d[(d.swing==1)&(d.bunt!=1)&d.plate_x.notna()&d.release_speed.notna()].copy(); d['y']=y; L.append(d)
W=pd.concat(L,ignore_index=True); W['h']=(W.plate_z-W.sz_bot)/(W.sz_top-W.sz_bot); W['s']=np.where(W.stand=='R',-1,1)*W.plate_x; W['bs']=W.bat_speed.where(W.bat_speed>=50); W['m']=100.*(W.whiff==1)
key=[W.pitch_type,pd.cut(W.s,[-9,-1.2,-.7,-.23,.23,.7,1.2,9]),pd.cut(W.h,[-9,-.3,0,.33,.66,1,1.3,9]),pd.cut(W.release_speed,[0,78,84,88,92,95,98,120]),W.strikes==2]
W['r']=W.m-W.groupby(key,observed=True).m.transform('mean')
W['aar']=W.attack_angle-W.groupby(key,observed=True).attack_angle.transform('mean') # the angle for the pitches swung at
g=W.groupby(['batter','y']); a=g.agg(n=('m','size'),aa=('aar','mean'),bs=('bs','mean'),r=('r','mean')).reset_index(); a=a[a.n>=400].dropna()
for c in ('aa','bs'): a[c+'0']=a[c]-a.groupby('y')[c].transform('mean')
def fit(X,y,w,i):
    X=np.column_stack([np.ones(len(y))]+X); A=np.linalg.inv(X.T@(X*w[:,None])); b=A@(X.T@(w*y)); e=y-X@b; S=np.zeros((X.shape[1],)*2)
    for k in np.unique(i): z=i==k; u=X[z].T@(w[z]*e[z]); S+=np.outer(u,u)
    return b,np.sqrt(np.diag(A@S@A))
b,s=fit([a.aa0.values,a.bs0.values,a.aa0.values**2],a.r.values,a.n.values.astype(float),a.batter.values); print(len(a),'hitter-seasons; angle spread %.2f; a degree: misses %+.2f (%.2f), a mph %+.2f, angle squared %+.3f (%.3f)'%(a.aa0.std(),b[1],s[1],b[2],b[3],s[3]))
b2=a.copy(); b2['y']+=1; M=a.merge(b2,on=['batter','y'],suffixes=('','_p')); b,s=fit([(M.aa0-M.aa0_p).values,(M.bs0-M.bs0_p).values],(M.r-M.r_p).values,np.minimum(M.n,M.n_p).values.astype(float),M.batter.values); print('same hitter a year apart',len(M),'a degree %+.2f (%.2f)'%(b[1],s[1]),'spread of change %.2f'%(M.aa0-M.aa0_p).std())
W=W.merge(a[['batter','y','aa0','bs0']],on=['batter','y']); F=['FF','SI','FC']
def cell(k,n):
    q=W[k].groupby(['batter','y']).agg(r=('r','mean'),n=('r','size'),aa=('aa0','first'),bs=('bs0','first')).reset_index().dropna(); b,s=fit([q.aa.values,q.bs.values],q.r.values,q.n.values.astype(float),q.batter.values); print('  %-26s %+.2f (%.2f)  mean misses %.1f'%(n,b[1],s[1],W[k].m.mean()))
fb=W.pitch_type.isin(F)
for t,k in (('fastballs',fb),('slow pitches',~fb)):
    for n,lo,hi in (('high (over the top third)',.66,9),('middle',.33,.66),('low',-9,.33)): cell(k&W.h.between(lo,hi),t+', '+n)
cell(fb&(W.release_speed>=96),'fastballs 96+'); cell(fb&(W.release_speed<93),'fastballs under 93'); cell(W.strikes==2,'two strikes'); cell(W.strikes<2,'before two')
