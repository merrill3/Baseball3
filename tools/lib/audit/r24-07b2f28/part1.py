# 7b2f28 (697), part 1: the pitcher's balls by the bat, MLB (years) ours less (error), of 1,000 low balls.   python3 -I -W ignore part1.py [t6]
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib28 import *
m,o=both(*sys.argv[1:]); P=lambda d:d.end==1; T=lambda d:pd.Series(True,index=d.index)
R=dict(had=P,hits=lambda d:P(d)&d.hit,errors=lambda d:P(d)&d.err,outs=lambda d:P(d)&~d.hit&~d.err); B=dict(through=lambda d:d.end>6,mid_had=lambda d:d.end.isin([4,6]),mid_hits=lambda d:d.end.isin([4,6])&d.hit,all_hits=lambda d:d.hit)
print('MLB %d, ours %d, ours alive on the mix %.0f'%(len(m),len(o),o.w.sum()**2/(o.w**2).sum()))
for n,w in (('693 weights','wf'),('by the bat','w')): print(n,'| '.join('%s %s'%(k,show(of1000(m,o,f,w=w))) for k,f in {**R,**B}.items()))
def rows(name,labs,cut):
    print('\n'+name+': '+' | '.join([*R,*B]))
    for i,l in enumerate(labs): q=lambda f:(lambda d:f(d)&cut(d,i)); print(' %-8s'%l+' | '.join((show if k in R else lambda r:'%.1f %.1f %+.1f (%.1f)'%(r[0],r[2],r[3],r[4]))(of1000(m,o,q(f))) for k,f in {**R,**B}.items()))
rows('speed',ES,lambda d,i:d.es==i); rows('launch',LS,lambda d,i:d.lb==i); rows('spray',SS,lambda d,i:d.spr==i); rows('blocks',['<70 mid','<70 side','70+ mid','70+ side'],lambda d,i:((d.es>=3)==(i>1))&((d.spr==1)==(i%2==0)))
print('\nhits less (error), speed down, launch across')
for i in range(7): print(' %-5s'%ES[i],' '.join('%+.2f (%.2f)'%of1000(m,o,lambda d:R['hits'](d)&(d.es==i)&(d.lb==j))[3:5] for j in range(4)))
C=sorted(((of1000(m,o,lambda d:R['hits'](d)&(d.es==i)&(d.lb==j)&(d.spr==k)),(i,j,k)) for i in range(7) for j in range(4) for k in range(3)),key=lambda z:-z[0][3])
print('ten largest: '+'; '.join('%s %s %s %.2f %.2f %+.2f (%.2f)'%(ES[c[0]],LS[c[1]],SS[c[2]],r[0],r[2],r[3],r[4]) for r,c in C[:10])); print('sum of plus cells %.1f, of minus cells %.1f'%(sum(r[3] for r,_ in C if r[3]>0),sum(r[3] for r,_ in C if r[3]<0)))
print('\nhits of 100 had, MLB (years) ours, by speed: '+'; '.join('%s %.0f (%s) %.0f'%(ES[i],a[0],' '.join('%.0f'%v for v in a[2]),b[0]) for i in range(7) for a,b in [(rM(m,P(m)&(m.es==i),HI),rO(o,(P(o)&(o.es==i)).values,o.hit.values*1.,o.w.values))]))
