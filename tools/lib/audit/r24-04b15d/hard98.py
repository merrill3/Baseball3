import numpy as np,os,pandas as pd,sys
S=os.environ['SCR']; rd=lambda a,e,w:np.fromfile(f'{S}/pit/{a}.{e}','<f4').reshape(-1,w)
y=pd.read_pickle(S+'/fo/m/sw.pkl'); y=y[(y.whiff!=1)&y.launch_angle.between(20,35)&y.launch_speed.notna()]
for lo,hi in((0,60),(60,75),(75,85),(85,90),(90,98),(98,130)): m=(y.launch_speed>=lo)&(y.launch_speed<hi); print('MLB %d-%d foul %.1f, share %.1f'%(lo,hi,100*(1-y.inplay[m].mean()),100*m.mean()))
for a in('e3-901','d0-901'):
    q=rd(a,'s16',8); s=rd(a,'s12',24)[q[:,0].astype(int)]; m=(q[:,3]>=20)&(q[:,3]<35); f=q[:,1]==1
    e0=s[:,16]-s[:,15]*(~f); e0=np.where(f,e0,e0/np.maximum(s[:,11],.05)*np.median(s[f&m,11]))  # same bar loss for both: like with like
    raw=s[:,16]; h=m&(raw>=98); print(a,'taken by the chance, of 98+: as recorded %.1f'%(100*f[h].mean()),'| of all at 20 to 35 %.1f'%(100*f[m].mean()),'| like with like (bar taken out) %.1f'%(100*f[m&(e0>=98)].mean()))
