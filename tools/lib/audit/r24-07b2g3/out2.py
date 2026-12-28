# 7b2g3: two checks. The rebuilt climb against the ball's own; and the depth where a bat misses least, by height, with the camera's error large, small and none on ours.   python -W ignore out2.py
from sw3 import *
o=[]
for s in (104,105): a=np.fromfile('/root/w/s7/g8-%d.f32'%s,'f4').reshape(-1,51); d=a[:,47]-a[:,20]; o.append(d[np.isfinite(d)])
o=np.concatenate(o); print('climb rebuilt less the ball\'s: 1 10 50 90 99',T(np.quantile(o,[.01,.1,.5,.9,.99]),'%.2f'),'over .1: %.2f of 100'%(100*(abs(o)>.1).mean()))
M=mlbs(); DB=[17,23,30,38,46]
def least(d):   # the depth the misses' curve is lowest at: a parabola through the shares by 3 in, 12 to 52
    b=np.arange(8,57,3.); g=np.digitize(d.front,b); m=np.array([(d.c.values[g==i]==0).mean() if (g==i).sum()>150 else np.nan for i in range(1,len(b))]); x=(b[:-1]+1.5)
    if np.isfinite(m).sum()<6: return np.nan,np.nan
    i=np.nanargmin(m); k=slice(max(0,i-2),i+3); j=np.isfinite(m[k]); p=np.polyfit(x[k][j],m[k][j],2)
    return np.clip(-p[1]/2/p[0],x[k][0],x[k][-1]),100*np.nanmin(m)
def show(n,d): print('  %-14s'%n,' | '.join('%s %s'%(kn,T([least(d[d.t.isin(k)&d.z.between(a,b)])[0] for a,b in ((0,1.5),(1.5,1.9),(1.9,2.4),(2.4,2.9),(2.9,3.4),(3.4,5))],'%.0f')) for kn,k in (('fastballs',(0,1)),('breaking',(3,4,5)),('slow',(6,7)))),flush=True)
print('depth of fewest misses, inches, by height (to 1.5 1.9 2.4 2.9 3.4, past)'); [show(y,M[M.yr==y]) for y in (2024,2025,2026)]; [show('ours, error %s'%e,our(err=e)) for e in (1.,.66,0.)]
def left(d,c):
    A=np.c_[np.ones(len(d)),d.front-30,(d.front-30)**2/100,d.ins,d.z-2.4,d.vz/10,(d.v-88)/10,(d.front-30)*(d.z-2.4),pd.get_dummies(d.t).values[:,1:]*1.,pd.get_dummies(d.pr).values[:,1:]*1.]; return d[c].values-A@np.linalg.lstsq(A,d[c].values,rcond=None)[0]
print('missed of 100 by climb past what depth and pitch say (-8 -4 0 4 8), error on ours'); [print('  ',e,T([100*(x.c.values[g==i]==0).mean() for i in range(6)],'%.0f'),'share',T([100*(g==i).mean() for i in range(6)],'%.0f')) for e in (1.,.66,0.) for x in [our(err=e)] for g in [np.digitize(left(x,'aa'),[-8,-4,0,4,8])]]
