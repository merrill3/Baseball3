# 7b2g5: true spread between hitters (150 fair balls up) in exit speed, launch, direction, by season; and the exit speed kept by turn.   python -W ignore spread.py ARM ..
import sys; ARMS_=sys.argv[1:]; sys.argv=['x']; from sw3 import *
def tr(d,c): g=d.groupby('batter')[c].agg(['mean','var','size']); g=g[g['size']>=150]; return np.sqrt(max(0,g['mean'].var()-(g['var']/g['size']).mean()))
R={}
for a in ARMS_:
    o=[]
    for s in (104,105,106,107): x=pd.DataFrame(np.fromfile('/root/w/ours/%s-%d.f32'%(a,s),'f4').reshape(-1,47).astype('f8'),columns=OC+['aim','usual','lands']); x=x[x.r==3]; o.append([tr(x,'ev'),tr(x,'la')])
    R[a]=np.array(o); d=R[a]-R[ARMS_[0]]; print('%-5s exit speed %.2f (each season %s) less the first %+.2f (%.2f) | launch %.2f, %+.2f (%.2f)'%(a,R[a][:,0].mean(),T(R[a][:,0],'%.2f'),d[:,0].mean(),d[:,0].std(ddof=1)/2,R[a][:,1].mean(),d[:,1].mean(),d[:,1].std(ddof=1)/2))
