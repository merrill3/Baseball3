# 7b2q: the candidate's plays at home, bases full: what was in hand when he threw there.   python3 -W ignore nohome.py > out/nohome.txt
from lib623 import *
o=ours('hbq',[603,604,605,606]); x=o[(o.occ==7)&(o.choice==4)]; b=x.m4<=.12; print('throws home %d; with .12 s or less there %d (%.0f of 100); nobody out %d, of those with .12 s or less %d; of all bases-full plays read, nobody out by such a throw %.1f of 100'%(len(x),b.sum(),100*b.mean(),(x.nout==0).sum(),((x.nout==0)&b).sum(),100*((x.nout==0)&b).sum()/(o.occ==7).sum()))
y=x[~b]; print('home if those are left out: %.1f of 100 (MLB 22.3)'%(100*len(y)/(o.occ==7).sum()))
print('two made of throws to second, by who, first alone: ours, MLB'); M=mlb(); h=ours('hb15',[603,604,605,606])
for n,P in (('pitcher',[1]),('first base',[3]),('second base',[4]),('third base',[5]),('short',[6])): print('  %-11s'%n,' '.join('%s %.0f (%d)'%(l,100*q.two.mean(),len(q)) for l,d in (('MLB',M),('hb15',h),('hbq',o)) for q in [d[(d.who=='1')&d.pos.isin(P)&(d['first']==2)]]))
