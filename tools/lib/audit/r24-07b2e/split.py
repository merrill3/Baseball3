# Part 1.1: the 3.7 split again, with the bat's direction as played. Six parts of hard flies (98 up, 20 to 40), opposite to pulled.   python3 split.py
from lib7e import *
m=have(big()); m6=have(big((2026,))); o=our(*G4); h=lambda p:100*np.histogram(p,D6)[0]/((p>-45)&(p<45)).sum()
for n,z in (('24-25',m),('26',m6)): q=z[HF(z)]; f=q[q.fair]; print('MLB %-5s as they flew                         '%n,T(h(f.p)),len(f)); print('MLB %-5s the rule on its hard fair balls      '%n,T(six(f)))
q=o[HF(o)&(o.meant>-900)]; f=q[q.fair]
print('ours, the rule, no lean, no scatter of the hitter',T(six(q,lean=False,wild=False))); print('... fair ones only                               ',T(six(f,lean=False,wild=False))); print('... with the scatter                              ',T(six(q,lean=False))); print('... with the lean                                 ',T(six(q,wild=False))); print('... with both                                     ',T(six(q)))
print('ours, as the rule meant them (drawn)               ',T(h(q.meant))); print('ours, as fielded                                  ',T(h(f.p))); print('hitter\'s lean sd %.2f, scatter mean %.3f sd %.3f; bell %.1f'%(q.lean.std(),q.wild.mean(),q.wild.std(),q.bell.mean()))
z=f[(f.p-f.meant).abs()<40]; print('fielded less meant, by where meant (-45 -30 -15 0 15 30 45): mean',T([(z.p-z.meant)[(z.meant>=a)&(z.meant<b)].mean() for a,b in zip(D6,D6[1:])]),'sd',T([(z.p-z.meant)[(z.meant>=a)&(z.meant<b)].std() for a,b in zip(D6,D6[1:])]))
c=f; print('homers among fair, fielded less meant: homers %.2f, others %.2f'%((c.p-c.meant)[c.hit==4].mean(),(c.p-c.meant)[c.hit!=4].mean())); print('fielded, homers and others apart:',T(h(c.p[c.hit==4])),'|',T(h(c.p[c.hit!=4])),' meant:',T(h(c.meant[c.hit==4])),'|',T(h(c.meant[c.hit!=4])))
