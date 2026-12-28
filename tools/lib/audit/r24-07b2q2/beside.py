# 7b2q part 3: MLB's first out and ours, of 100 plays.   python3 -W ignore beside.py h8 hb15 > out/beside.txt
import sys; sys.path[:0]=['../r24-07b2q']; from lib623 import *
M=mlb(); O={a:ours(a,[619,620,621,622],'/root/w/r628') for a in sys.argv[1:]}; A=dict(MLB=M,**O); R=lambda n,x:'  %-5s %6d | home %4.1f third %4.1f second %4.1f first %4.1f none %4.1f | two %4.1f'%(n,len(x),*row(x))
print('one of 100 plays: MLB error at 50: %.1f of 1,400'%(50/1400**.5))
for s in S4: print('ON',s); [print(R(n,d[d.who==s])) for n,d in A.items()]
for y in (2024,2025,2026): print('MLB',y,' '.join('%s: %s'%(s,' '.join('%.0f'%v for v in row(M[(M.who==s)&(M.y==y)]))) for s in S4))
for s in S4:
    print('ON',s,'by who has it')
    for p in range(1,7): [print('%d'%p,R(n,d[(d.who==s)&(d.pos==p)])) for n,d in A.items()]
    print('ON',s,'by speed off the bat')
    for a,b in ((0,70),(70,85),(85,95),(95,125)): [print('%d-%d'%(a,b),R(n,d[(d.who==s)&d.ev.between(a,b,inclusive='left')])) for n,d in A.items()]
    print('ON',s,'by outs'); [print(o,R(n,d[(d.who==s)&(d.outs==o)])) for o in (0,1) for n,d in A.items()]
print('who has the ball, of 100, by men on (P C 1B 2B 3B SS)'); [print(s,n,' '.join('%5.1f'%(100*(d[d.who==s].pos==p).mean()) for p in range(1,7)),'| middle of ft from home %.0f'%np.hypot(d[d.who==s].wx,d[d.who==s].wy).median(),'| mph %.1f launch %.1f'%(d[d.who==s].ev.mean(),d[d.who==s].la.mean())) for s in S4 for n,d in A.items()]
print('third baseman, ft from home, men on third: middle, 10, 90'); [print(s,n,np.round(np.hypot(x.wx,x.wy).quantile([.1,.5,.9]).values)) for s in S4 for n,d in A.items() for x in [d[(d.who==s)&(d.pos.between(3,6))]]]
