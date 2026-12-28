# 7b2r5e: gates E1 to E4 and the score's reads, seasons of a new arm beside a8 on the same seeds; then MLB's flies through the built game's parts with and without the habit.   SEEDS=104,105,106,107 python3 -W ignore told.py DIR h8 [h8-keep] > out/told-score.txt
import sys,os; D=sys.argv[1]; AR=sys.argv[2:]; sys.argv=sys.argv[:1]
from habit import *
S=[int(x) for x in os.environ.get('SEEDS','104,105,106,107').split(',')]; g=FORMS['behind by 3+, 4th on (ruled)']; X={k:mine(S,D,k) for k in ['a8']+AR}
p_=lambda d,f:100*d[f(d)].went.mean(); o_=lambda d,f:100*d[f(d)].o.sum()/max(1,d[f(d)].went.sum())
def er(d,f): v=[p_(d[d.seed==s],f) for s in S]; p=p_(d,f); return max(np.std(v,ddof=1)/len(S)**.5,np.sqrt(p*(100-p)/f(d).sum()))
RW=[('E2 behind by 3+, 4th on',g,6),('E3 other scores, none out',lambda d:~g(d)&(d.outs==0),5),('E3 other scores, one out',lambda d:~g(d)&(d.outs==1),5),('... within .6 s: behind 3+',lambda d:g(d)&d.s.between(-.6,.6),0),('... within .6 s: other',lambda d:~g(d)&d.s.between(-.6,.6),0),('behind 3+, innings 1 to 3',lambda d:(d_(d)>=3)&(d.inn<4),0),('behind by 2, 4th on',lambda d:(d_(d)==2)&(d.inn>=4),0),('ahead by 3+',lambda d:d_(d)<=-3,0),('right field',lambda d:d.pos==9,0),('all',lambda d:d.m>-99,0)]
def e1(a): w,s=a; return rd((w,'behind by 3+, 4th on (ruled)',s))
if __name__=='__main__':
    for k in X: DS[k]=X[k]
    with Pool(4) as p: R=dict(zip([(k,s) for k in X for s in [None]+list(range(16))],p.map(e1,[(k,s) for k in X for s in [None]+list(range(16))])))
    print('E1 the habit read as MLB\'s is (+.18 within .10; MLB\'s own read +.19): '+' | '.join('%s %+.3f (%.3f)'%(k,R[(k,None)][0][1],np.std([R[(k,s)][0][1] for s in range(16)])) for k in X))
    print('\nTRIES HOME of 100 (error) and outs of 100 tries: MLB (luck) | '+' | '.join(X))
    for n,f,w in RW:
        m=p_(M,f); print('  %-28s %5.1f (%.1f) %4.1f | '%(n,m,np.sqrt(m*(100-m)/f(M).sum()),o_(M,f))+' | '.join('%5.1f (%.1f) %4.1f [%d]'%(p_(X[k],f),er(X[k],f),o_(X[k],f),f(X[k]).sum()) for k in X)+(' || within %d: '%w+', '.join('%s %+.1f %s, room %.1f'%(k,p_(X[k],f)-m,'pass' if abs(p_(X[k],f)-m)<=w else 'MISS',(w-abs(p_(X[k],f)-m))/er(X[k],f)) for k in AR) if w else ''))
    for k in AR: v=[X[k][X[k].seed==s].went.mean()*100-X['a8'][X['a8'].seed==s].went.mean()*100 for s in S]; print('E4 all tries, %s less a8: %+.2f (%.2f) within 1.5; by season %s'%(k,X[k].went.mean()*100-X['a8'].went.mean()*100,np.std(v,ddof=1)/len(S)**.5,' '.join('%+.1f'%x for x in v)))
    sys.path[:0]=[H6+'/../r24-07b2r5h',H6+'/../r24-07b2r5j']; from fit import play2,rows; from proof2 import PC,HOME; G=g(M).values; gt=np.tile(G,80); ou=np.tile(M.outs.values,80)
    print("\nMLB'S FLIES THROUGH THE BUILT GAME'S PARTS, tries of 100\n  MLB                    behind 3+ %.1f; others %.1f | %s"%(100*M.went[G].mean(),100*M.went[~G].mean(),rows(M)))
    for n,pl,mo in (('a8',.25,0.),('h8: plate .23, .18',.23,.18),('plate .25 kept, .18',.25,.18)):
        x=[play2(M,PC,HOME,pl+mo*G,0.,.34,reps=80,seed=s) for s in range(5,11)]; z=np.array([[100*y.went.values[gt].mean(),100*y.went.values[~gt].mean(),100*y.o.values[gt].sum()/y.went.values[gt].sum(),100*y.went.mean()] for y in x]); print('  %-22s behind 3+ %.1f (outs of tries %.1f); others %.1f; all %.2f | %s'%(n,z[:,0].mean(),z[:,2].mean(),z[:,1].mean(),z[:,3].mean(),rows(pd.concat(x))))
