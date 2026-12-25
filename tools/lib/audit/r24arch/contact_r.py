import pandas as pd,numpy as np,glob
T=pd.read_pickle('t.pkl'); z=lambda c:(T[c+'_z']/T[c+'_z'].std()).values
C=-z('misses'); P=z('batspeed'); O=[z(c) for c in ('squared','la_sd','lift','chase','zswing')]
def ols(X,y,g):
    X=np.column_stack([np.ones(len(y))]+X); XI=np.linalg.inv(X.T@X); b=XI@X.T@y; e=y-X@b; S=np.zeros((X.shape[1],)*2)
    for i in np.unique(g): s=X[g==i].T@e[g==i]; S+=np.outer(s,s)
    return b,np.sqrt(np.diag(XI@S@XI))
b,s=ols([C,P,C*P]+O,z('wOBA'),T.id.values); print('contact,power,contactxpower',b[1:4].round(3),s[1:4].round(3))
for n,k in (('slow',P<np.quantile(P,1/3)),('mid',(P>=np.quantile(P,1/3))&(P<np.quantile(P,2/3))),('fast',P>=np.quantile(P,2/3))):
    b,s=ols([C[k],P[k]]+[o[k] for o in O],z('wOBA')[k],T.id.values[k]); print(n,'contact slope, others held',b[1].round(3),s[1].round(3),'raw r',np.corrcoef(C[k],z('wOBA')[k])[0,1].round(2))
cols='game_pk at_bat_number batter outs_when_up on_3b on_1b on_2b events delta_run_exp bunt release_speed whiff swing pitcher'.split(); R=[]
for y in (2024,2025,2026):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=cols,low_memory=False) for f in glob.glob(f'/root/b3-audit/cache/pitches-{y}-*.tsv.gz')],ignore_index=True)
    for c in cols:
        if c!='events': d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    p=d.groupby('pitcher')[['whiff','swing']].sum(); p=(p.whiff/p.swing)
    g=d.groupby(['game_pk','at_bat_number']); a=g.agg(batter=('batter','last'),outs=('outs_when_up','last'),t=('on_3b','last'),rv=('delta_run_exp','sum'),pit=('pitcher','last')); a['t']=a.t.notna(); a['pw']=a.pit.map(p); a['y']=y; R.append(a.reset_index())
a=pd.concat(R); m=T[['id','y','misses_z','batspeed_z','squared_z','la_sd_z','chase_z','lift_z']]; a=a.merge(m,left_on=['batter','y'],right_on=['id','y']).dropna()
def sl(q,n):
    X=[-q[c] if c=='misses_z' else q[c] for c in ('misses_z','batspeed_z','squared_z','la_sd_z','chase_z','lift_z')]; b,s=ols([x.values/T[c].std() for x,c in zip(X,('misses_z','batspeed_z','squared_z','la_sd_z','chase_z','lift_z'))],q.rv.values,q.batter.values); print(n,len(q),'runs a PA per SD contact %.4f (%.4f), power %.4f (%.4f)'%(b[1],s[1],b[2],s[2]))
s3=a.t&(a.outs<2); sl(a[s3],'3rd, <2 out'); sl(a[~s3],'all else')
h=a.pw.quantile([1/3,2/3]).values; sl(a[a.pw<h[0]],'low-whiff pitchers'); sl(a[a.pw>=h[1]],'high-whiff pitchers')
