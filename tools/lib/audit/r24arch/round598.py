import sys,glob,pandas as pd,numpy as np
D,LB=sys.argv[1],sys.argv[2]
lb=pd.read_csv(LB,encoding='utf-8-sig')
use=['batter','type','launch_speed','launch_angle']
d=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda c:c in use,low_memory=False) for f in sorted(glob.glob(D+'/pitches-2025-*.tsv.gz'))])
x=d[(d.type=='X')&d.launch_angle.notna()&d.launch_speed.notna()]
print('balls by written degree -3..3:',x.launch_angle.value_counts().reindex(range(-3,4)).tolist())
print('exit speed last digit share:',(x.launch_speed*10%10).round().value_counts(normalize=True).sort_index().round(3).tolist())
g=x.groupby('batter').agg(n=('launch_angle','size'),la=('launch_angle','mean'),ev=('launch_speed','mean'),neg=('launch_angle',lambda a:(a<0).mean()),zero=('launch_angle',lambda a:(a==0).mean())).reset_index()
m=lb.merge(g,left_on='player_id',right_on='batter'); m=m[(m.n-m.attempts).abs()<=3]
da=(m.la-m.avg_hit_angle.astype(float)).values.astype(float); de=(m.ev-m.avg_hit_speed.astype(float)).values.astype(float); m=m.assign(neg=m.neg.astype(float))
X=np.column_stack([np.ones(len(m)),m.neg.values.astype(float)-m.neg.mean(),de-de.mean()])
b,res,_,_=np.linalg.lstsq(X,da,rcond=None); r=da-X@b; se=np.sqrt(np.diag(np.linalg.inv(X.T@X))*r.var(ddof=3))
print('da = %.3f(%.3f) + %.2f(%.2f)*(share negative, centred at %.3f) + %.3f(%.3f)*(exit diff, centred at %.3f); left sd %.3f'%(b[0],se[0],b[1],se[1],m.neg.mean(),b[2],se[2],de.mean(),r.std()))
X=np.column_stack([np.ones(len(m)),m.neg.values.astype(float)]); b,_,_,_=np.linalg.lstsq(X,da,rcond=None); print('da = %.3f + %.3f*share negative  (cut toward zero would be -.5 + 1.0; floor -.5 + 0; nearest 0 + 0)'%(b[0],b[1]))
print('corr(da, de)=%.2f  corr(da,neg)=%.2f'%(np.corrcoef(da,de)[0,1],np.corrcoef(da,m.neg)[0,1]))
