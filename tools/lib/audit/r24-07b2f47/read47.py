# 7b2f47 (716): the table by man.   python3 -I -W ignore read47.py ARM ..
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib47 import *
A=sys.argv[1:]; M,O=load(A); print('low balls: MLB %d; '%len(M)+' '.join('%s %d'%(a,len(o)) for a,o in O.items())); F=lambda d:((d.bases==1)&(d.outs<2)).values
print('OF 100 LOW BALLS HE HAD; *x = errors off, past two')
for c,t in (('a','(a) event'),('glove','  own glove'),('throw','  own throw'),('rest','  other man/no words'),('b','(b) kinds ours makes'),('c','(c) all')):
    for p in PS: show(t+' '+NP[p],*row(M,O,p,c),yrs=c in 'a glove')
print('BY SPEED')
for c in ('a','glove','throw','b','c'):
    for p in PS:
        for b in BD3: show('%s %s %d-%d'%(c,NP[p],*b),*row(M,O,p,c,b))
print('FIRST BASE, FIRST ONLY, UNDER TWO OUTS')
for c in 'a','b','c': show(c,*row(M,O,3,c,sm=F))
print('HITS OF 1,000 LOW BALLS: by the bat; 693 weights')
for t,f in [(NP[p],lambda d,p=p:(d.end==p)&d.hit) for p in PS]+[('infield',lambda d:d.end.between(1,6)&d.hit)]:
    print('  %-8s'%t,' || '.join('MLB %.1f (%.1f)'%tuple(x[0][0])+''.join(' %s %.1f (%.1f)'%(a,*z[1]) for a,z in zip(O,x)) for x in [[hits(M,o,f,w) for o in O.values()] for w in ('wb','wf')]))
print('DOUBLE PLAYS, the four, of 100 chances'); D=lambda d:F(d)&d.end.between(3,6).values; show('dp',rate((M.turn&D(M)),D(M),M.y.values),{a:rate(((o.code==5)&D(o)),D(o),o.y.values) for a,o in O.items()})
for a in A: b=[[float(v) for v in open(W+'s31/%s-%d.f32.b'%(a,s)).read().split()] for s in SE]; print(a,'errors a game %.3f, runs a team-game %.3f (%s)'%(sum(v[1] for v in b)/sum(v[0] for v in b),sum(v[2] for v in b)/2/sum(v[0] for v in b),' '.join('%.2f'%(v[2]/v[0]/2) for v in b)))
