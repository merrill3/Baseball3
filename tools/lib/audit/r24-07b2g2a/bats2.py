# 7b2g2a: the bat's speed by place, all swings of 50 mph up and fair balls: MLB's middle, ours less; by side (cols) and height (rows); by type.   python3 -W ignore bats2.py [2026]
from g3 import *; M=real(); E=pd.read_pickle('/root/w/g2-bench%s.pkl'%YY[0]); a,b=[x[x.bat>=50] for x in (M,E)]
S4=[-2.5,-1.1,-.8,-.5,-.2,.1,.4,.7,1,2]; H4=[.3,1.2,1.6,2,2.4,2.8,3.2,3.6,4.6]
for nm,f in (('all swings, middle',lambda x:x.c>=0),('fair, middle',lambda x:x.c==2)):
    print('\n##',nm,'side',S4); m,x=a[f(a)],b[f(b)]
    for z0,z1 in zip(H4,H4[1:]): print('  z %.1f MLB %s | less %s'%(z0,*[' '.join('%5.1f'%v if fm else '%+5.1f'%v for v in vals) for fm,vals in ((1,[m[m.z.between(z0,z1)&m.ins.between(p,q)].bat.median() if (m.z.between(z0,z1)&m.ins.between(p,q)).sum()>150 else np.nan for p,q in zip(S4,S4[1:])]),(0,[x[x.z.between(z0,z1)&x.ins.between(p,q)].bat.median()-m[m.z.between(z0,z1)&m.ins.between(p,q)].bat.median() if (m.z.between(z0,z1)&m.ins.between(p,q)).sum()>150 else np.nan for p,q in zip(S4,S4[1:])]))]))
    print('  by type',T([x[x.t==t].bat.median()-m[m.t==t].bat.median() for t in range(8)],'%+.1f'),'| type x strikes',T([x[(x.t==t)&(x.strikes==s)].bat.median()-m[(m.t==t)&(m.strikes==s)].bat.median() for t in range(8) for s in range(3)],'%+.1f'))
print('\n fair less all, same swing group: MLB %+.2f, ours %+.2f'%(a[a.c==2].bat.mean()-a.bat.mean(),b[b.c==2].bat.mean()-b.bat.mean()))
r=lambda x:x.bat-x.groupby('batter').bat.transform('mean') if 'batter' in x else x.bat
for n,x in (('MLB',a),): e=r(x); print('  MLB inside a hitter: missed %+.2f foul %+.2f fair %+.2f'%tuple(e[x.c==k].mean() for k in range(3)))
