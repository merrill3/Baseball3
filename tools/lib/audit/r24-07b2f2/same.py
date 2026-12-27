# 7b2f2, 1.3: the same place, picked up; doubles and triples of 100 hits an outfielder has, bases empty: low balls (-25 to 14) and balls above 14, by direction (rows, + toward right) and feet from home (columns). MLB | ours, and balls (MLB; ours).   python3 -W ignore same.py LOWNAME HIGHNAME [YEARS]
from lib import *; Y=[int(y) for y in (sys.argv[3] if len(sys.argv)>3 else '2024,2025').split(',')]; R=[150,225,250,275,300,325,420]; W=[-47,-42,-38,-32,-24,-12,12,24,32,38,42,47]
for k,n,t in (('low',sys.argv[1],'launch -25 to 14'),('high',sys.argv[2],'above 14')):
    L=mlb(k); O=ours(n,L); O['y']=L.y.values[O.i.astype(int)]; O['rr']=np.hypot(O.x,O.y_); O['w']=O.sp; L['rr']=L.far; L['w']=L.p; f=lambda d:d[d.y.isin(Y)&(d.b==0)&d.h.between(1,3)&(d.pos>=7)&(d.rr>=150)]
    if k=='low': f0=f; f=lambda d:f0(d)[f0(d).la<14]
    g=lambda d:d.assign(d2=100.*(d.h>1)).groupby([pd.cut(d.w,W,labels=False),pd.cut(d.rr,R,labels=False)]).d2.agg(['mean','size']); a,b=g(f(L)),g(f(O)); print('\n%s | from feet '%t+' '.join('%4d'%x for x in R[:-1]))
    for i in range(len(W)-1): z=lambda q,c:' '.join('%4.0f'%q[c].get((i,j),np.nan) if q['size'].get((i,j),0)>=15 or c=='size' else '   .' for j in range(6)); print('%4d to %4d | MLB %s | ours %s | n %s ; %s'%(W[i],W[i+1],z(a,'mean'),z(b,'mean'),z(a,'size'),z(b,'size')))
