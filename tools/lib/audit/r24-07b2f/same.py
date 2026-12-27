# 7b2f, 540.2 and .3: the same play in both frames (join.py), 60 mph up.   python3 -W ignore same.py
from lib import *; j=pd.read_pickle('/root/w/j.pkl'); j=j[(j.mph>=60)&(j.launch_angle<10)&j.wp.notna()&(j.tp.abs()<50)&(j.wp.abs()<50)].copy(); j['d']=j.wp-j.tp; N={3:'1B',4:'2B',5:'3B',6:'SS'}
print('OUTS, the same play: tracked x y | written x y (feet) | written less tracked, degrees: mean (error), middle; 2026 alone')
for s in 'RL':
    for p in (5,6,4,3): q=j[(j.stand==s)&(j.pos==p)&(j.out==1)]; print(' ',s,N[p],'%6d  %6.1f %6.1f | %6.1f %6.1f | %+.1f (%.2f) %+.1f | %+.1f'%(len(q),q.tx.mean(),q.ty.mean(),q.wx.mean(),q.wy.mean(),q.d.mean(),q.d.std()/len(q)**.5,q.d.median(),q[q.y==2026].d.mean()))
o=j[j.out==1]; print('outs by tracked place, degrees written less tracked:'); [print('  %4d to %3d  R %+.1f  L %+.1f'%(a,a+10,*[o[(o.stand==s)&o.tp.between(a,a+10)].d.mean() for s in 'RL'])) for a in range(-45,45,10)]
h=j[(j.hit==1)&(j.hit_location>=7)]; print('\nHITS an outfielder picks up: written less tracked, degrees (n), by tracked place; R | L'); [print('  %4d to %3d  '%(a,a+10)+' | '.join('%+.1f (%d)'%(q.d.mean(),len(q)) for q in [h[(h.stand==s)&h.tp.between(a,a+10)] for s in 'RL'])) for a in range(-45,45,10)]
print('  ... by written place, so that neither reading picks the balls alone'); [print('  %4d to %3d  '%(a,a+10)+' | '.join('%+.1f (%d)'%(q.d.mean(),len(q)) for q in [h[(h.stand==s)&h.wp.between(a,a+10)] for s in 'RL'])) for a in range(-45,45,10)]
b=j[j.attack_direction.notna()&j.plate_x.notna()&j.release_speed.notna()&(j.mph>=75)&(j.launch_angle>-20)].copy(); r=np.random.default_rng(2); X=GX(b.wx)+0; Y=GX(b.wy)+0; b['wg']=np.degrees(np.arctan2(X,Y))   # written, put on the same 15 ft grid
def C(q): la,ev=q.launch_angle/10,(q.mph-90)/10; return np.c_[np.ones(len(q)),la,la**2,ev,ev**2,la*ev,q.plate_x,q.plate_z,q.release_speed/10,q.plate_x*la]
def fit(q,cols):
    A=C(q); [A:=np.c_[A,q[c]/10,(q[c]/10)**2,q[c]/10*q.plate_x] for c in cols]; k=np.arange(len(q))%2==0; y=q.attack_direction.values; f=lambda u,v:((y[v]-A[v]@np.linalg.lstsq(A[u],y[u],rcond=None)[0])**2).mean(); return ((f(k,~k)+f(~k,k))/2)**.5
print('\nTHE BAT: spread of its direction left over, degrees (fit on half, read on the other): without a direction | tracked | written | written on the 15 ft grid | both')
for t,z in (('outs',b[b.out==1]),('hits',b[(b.hit==1)&(b.hit_location>=7)])):
    for s in 'RL':
        for p in (0,5,6,4,3):
            q=z[(z.stand==s)&((z.pos==p) if p else True)]
            if len(q)>400: print('  %s %s %-4s %6d  %.2f | %.2f | %.2f | %.2f | %.2f'%(t,s,N.get(p,'all'),len(q),fit(q,[]),fit(q,['tp']),fit(q,['wp']),fit(q,['wg']),fit(q,['tp','wg'])))
print('\nTHE ARCHITECT\'S TEST in each frame: outs off the hits at the same direction, launch, speed, pitch place held (degrees of field; error)')
Z={'R':((5,-42,-27),(6,-24,-10),(4,2,20),(3,26,40)),'L':((5,-34,-16),(6,-14,2),(4,14,30),(3,30,44))}
for s in 'RL':
    for p,lo,hi in Z[s]:
        t='  %s %s '%(s,N[p])
        for c in ('wp','tp'):
            k=b[(b.stand==s)&(b[c]>=lo)&(b[c]<hi)&((b.out==1)|((b.hit==1)&(b.hit_location>=7)))]; pc=k[c]-k[c].mean(); A=np.c_[C(k),pc,pc**2,pc**3,k.out]; m=np.linalg.lstsq(A,k.attack_direction,rcond=None)[0]; e=k.attack_direction-A@m; se=(np.linalg.inv(A.T@A)[-1,-1]*e.var())**.5; sl=m[-4]; t+=' %s %+.1f (%.1f)'%('written' if c=='wp' else '| tracked',-m[-1]/sl,se/abs(sl))
        print(t)
