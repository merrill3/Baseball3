# 7b2h3 (563): the reach gate's cells for each arm: at 90 to 98 mph and 98 up; "." under 50 plays on either side.   python3 -W ignore reach.py ARM .. [YEARS=2026]
#   (outs of 100 plays an infielder was asked for, by feet to his side, ours less MLB; judge.py counts those past 8)
import sys; from judge import *
f=lambda v:' '.join('  .' if x!=x else '%+3.0f'%x for x in v)
def one(n):
    O=asked(ours(n)); r=['== '+n]
    for p,t in ((5,'3B'),(6,'SS'),(4,'2B'),(3,'1B')):
        for e in MPH: a,k=RA[(p,e[0])]; c,j=reach(O,p,e); x=(c-a).where((k>=50)&(j>=50)); r.append('%s %3d up  %s   past 8: %d; mean %+.1f'%(t,e[0],f(x),(x.abs()>8).sum(),x.mean()))
    return '\n'.join(r)
if __name__=='__main__':
    print('feet from the spot, middles: '+' '.join('%3.0f'%v for v in F[:-1]+2.5))
    with mp.Pool(4) as p: print('\n'.join(p.imap(one,N)))
