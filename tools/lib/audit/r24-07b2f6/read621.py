import numpy as np,pandas as pd
q=pd.read_pickle('/root/w/q.pkl'); yy=q.y.values
def r(f,m):
    o=np.fromfile('/root/w/t/%s.f32'%f,'f4').reshape(-1,28); o=o[o[:,15]==0]; i=o[:,0].astype(int); t=(o[:,2]>=6)&(o[:,2]<=8); h=o[:,18]>0; return ' '.join('%.1f'%(1000*t[k].mean()) for k in ([yy[i]<2026,yy[i]==2026] if m else [slice(None)]))+' ih %.1f'%(1000*(h&~t).mean())
print('through of 1,000, today\'s legs (error about .7): MLB\'s balls 2024-25, 2026 | g8\'s balls')
for z,n in (('B','the bare rule'),('F','rule and 579\'s left-over, a bell (615\'s MLB starts)'),('E','rule and MLB\'s left-over as shaped, first base too'),('S0','our rule, scatter 0'),('S4','4'),('S5','5'),('S6','6'),('S75','7.5'),('O','7.5 (615)')): print('  %-55s %s | %s'%(n,r('v0-'+z,1),r('v0-g8'+z,0)))
