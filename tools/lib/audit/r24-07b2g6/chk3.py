# the 3D collision against the flat one: with no tilt, a square swing and no break it must be the engine's own; and what each part moves
from fit1 import *; x,D=ready1(ours6('g8'),60000); fl=turn1(x,D,dict(W0)); os.environ['KEEP']='none'
y=x.copy(); y['ad0']=0.; y['hx']=0.; import fit1; fit1.KW='none'; a=turn1(y,D,dict(W0)); b=turn1(y,D,dict(W0,T3=3.0001,T3z=0,T3n=0)); ok=abs(a[2])<80
print('near-flat 3D less the engine: launch 1 50 99',T(np.quantile((b[4]-a[4])[ok],[.01,.5,.99]),'%.2f'),'speed',T(np.quantile((b[3]-a[3])[ok],[.01,.5,.99]),'%.2f'))
for n,k in (('hangs 33',{}),('no side break',dict(T3s=0))):
    c=turn1(x,D,dict(W0,T3=33.1,**k)); f=turn1(x,D,dict(W0)); g=abs(f[2])<60
    print(n,'speed less flat',T(np.quantile((c[3]-f[3])[g],[.1,.5,.9]),'%.1f'),'| turn 10 50 90',T(np.quantile(c[0],[.1,.5,.9]),'%.1f'),'flat',T(np.quantile(f[0],[.1,.5,.9]),'%.1f'))
