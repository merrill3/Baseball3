# 7b2f8 (631), 3: why 540's bat told a hit's WRITTEN place better and ref8.py the tracked one: 540's own table (same.py) on 540's own pairs, all of them, then without the pairs whose two places lie more than N degrees apart (wrong pairs: the written place and the bat come from one record, so only the tracked place suffers).   run.py why8.py
import numpy as np,pandas as pd
j=pd.read_pickle('/root/w/j.pkl'); j=j[(j.mph>=75)&(j.launch_angle<10)&(j.launch_angle>-20)&(j.tp.abs()<50)&(j.wp.abs()<50)&j.attack_direction.notna()&j.plate_x.notna()&j.release_speed.notna()&(j.hit==1)&(j.hit_location>=7)].copy(); j['g']=(j.wp-j.tp).abs(); N={3:'1B',4:'2B',5:'3B',6:'SS'}
def C(q): la,ev=q.launch_angle/10,(q.mph-90)/10; return np.c_[np.ones(len(q)),la,la**2,ev,ev**2,la*ev,q.plate_x,q.plate_z,q.release_speed/10,q.plate_x*la]
def fit(q,c): A=C(q); A=np.c_[A,q[c]/10,(q[c]/10)**2,q[c]/10*q.plate_x]; k=np.arange(len(q))%2==0; y=q.attack_direction.values; f=lambda u,v:((y[v]-A[v]@np.linalg.lstsq(A[u],y[u],rcond=None)[0])**2).mean(); return ((f(k,~k)+f(~k,k))/2)**.5
print('pairs apart by more than 15, 20, 25, 40 degrees, of 100:',' '.join('%.2f'%(100*(j.g>x).mean()) for x in (15,20,25,40)),'')
for s in 'RL':   # by hand: the bat's sign is the field's for one hand and turned for the other
    z=j[(j.stand==s)&(j.g>25)]; y=j[(j.stand==s)&(j.g<=15)]; print('  %s: the bat against a hit\'s direction, correlation: pairs over 25 apart (n %d) written %.2f, tracked %.2f | pairs within 15 written %.2f, tracked %.2f'%(s,len(z),*[d.attack_direction.corr(d[c]) for d in (z,y) for c in ('wp','tp')]))
print('left over, tracked | written: all pairs ; within 40 ; 25 ; 20 ; 15 degrees')
for s in 'RL':
    for p in (0,5,6,4,3): z=j[(j.stand==s)&((j.pos==p) if p else True)]; print('  %s %-4s'%(s,N.get(p,'all')),' ; '.join('%d: %.2f | %.2f'%(len(q),fit(q,'tp'),fit(q,'wp')) for q in [z[z.g<=x] for x in (999,40,25,20,15)]))
print('control, by side and fielder: pairs over 25 apart, of 100 (n); of those, the bat\'s correlation with written, tracked; the place 90 of 100 of the others agree within')
for s in 'RL':
    for p in (5,6,4,3): z=j[(j.stand==s)&(j.pos==p)]; w=z[z.g>25]; g=z[z.g<=25]; print('  %s %s  %.1f (%d)  %.2f, %.2f  | the rest %.2f, %.2f  %.1f'%(s,N[p],100*len(w)/len(z),len(w),*[d.attack_direction.corr(d[c]) for d in (w,g) for c in ('wp','tp')],g.g.quantile(.9)))
# made wrong on purpose: 1.6 of 100 of the clean pairs given another pair's tracked place of the same side: does that alone turn the bat round?
c=j[j.g<=15].copy(); r=np.random.default_rng(1); c['bad']=c.tp
for s in 'RL': i=np.flatnonzero((c.stand==s).values); k=r.choice(i,int(.016*len(i)),replace=False); c.iloc[k,c.columns.get_loc('bad')]=c.tp.values[r.permutation(k)]
print('made wrong on purpose (1.6 of 100 of the clean pairs handed each other\'s tracked place): left over, tracked clean | tracked with wrong ones | written: ',' ; '.join('%s %.2f | %.2f | %.2f'%(s,*[fit(c[c.stand==s],x) for x in ('tp','bad','wp')]) for s in 'RL'))
