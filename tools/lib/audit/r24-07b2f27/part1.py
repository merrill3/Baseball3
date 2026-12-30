# 7b2f27, part 1: second or first, the choice or the race.   python3 -I -W ignore part1.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib27 import *
m,o=sets(); W1=lambda d:d.went; O2=lambda d:d.out2; none=lambda d:~(d.went|d.out1|d.wild)
print('balls: MLB %d, ours %d. Of 100 balls had: MLB (years) error | ours (seasons) error'%(len(m),len(o)))
def row(t,a,b):
    r=[]
    for n,q,A,B in (('went',W1,a,b),('out of 100 gone',O2,won(a),won(b)),('out at second',O2,a,b),('first only',lambda d:d.out1,a,b),('nobody',none,a,b),('error on the throw',lambda d:d.wild,a,b)):
        if len(A)<40 or len(B)<40: continue
        x,y=pc(A,q),pc(B,q); r.append('%s %.1f (%s) %.1f | %.1f (%s) %.1f'%(n,x[0],f1(x[2]),x[1],y[0],f1(y[2]),y[1]))
    print('%-16s n %d %d; '%(t,len(a),len(b))+'; '.join(r))
for p in (3,4,5,6,1,2):
    a,b=m[m.end==p],o[o.end==p]; row(nm[p],a,b)
    for (l,h),t in zip(EV,en): row('  '+t,a[(a.ev>=l)&(a.ev<h)],b[(b.ev>=l)&(b.ev<h)])
a,b=m[m.end.between(3,6)],o[o.end.between(3,6)]; row('the four',a,b)
for (l,h),t in zip(EV,en): row('  '+t,a[(a.ev>=l)&(a.ev<h)],b[(b.ev>=l)&(b.ev<h)])
x=m[(m.end==3)&m.turn]; print('first baseman, two men named in the double play (steps on first first): %.1f of 100 of his (%s)'%(100*(x.men==2).mean(),f1(100*(x.men==2)[x.y==y].mean() for y in Y)))
print('\ncells: man, speed, feet from second: went MLB, ours, less (error); out of 100 gone less (error)'); C=[]
for p in P4:
    q=np.percentile(m.d2[m.end==p],[33.3,66.7])
    for (l,h),t in zip(EV,en):
        for i in range(3):
            f=lambda d:d[(d.end==p)&(d.ev>=l)&(d.ev<h)&(np.digitize(d.d2,q)==i)]; a,b=f(m),f(o); ok=len(a)>=40 and len(b)>=40
            if not ok: print('%s %s %d too few (%d %d)'%(nm[p],t,i,len(a),len(b))); continue
            x,y=pc(a,W1),pc(b,W1); u,v=pc(won(a),O2),pc(won(b),O2); D,e=y[0]-x[0],np.hypot(x[1],y[1]); D2,e2=v[0]-u[0],np.hypot(u[1],v[1]); C.append((h<=90,p,D>=5 and D>2*e,abs(D)<=5 and D2>=5,D,D2,len(a))); print('%-7s%-9s%s ft n %d %d: %.0f %.0f %+.1f (%.1f); %.1f %.1f %+.1f (%.1f)'%(nm[p],t,('under %.0f'%q[0],'%.0f to %.0f'%tuple(q),'%.0f up'%q[1])[i],len(a),len(b),x[0],y[0],D,e,u[0],v[0],D2,e2))
c=[z for z in C if z[0]]; print('under 90: cells %d; choice by the rule %d; race by the rule %d; by man (choice/cells): %s; weighted by MLB: went %+.1f, out of 100 gone %+.1f'%(len(c),sum(z[2] for z in c),sum(z[3] for z in c),' '.join('%s %d/%d'%(nm[p],sum(z[2] for z in c if z[1]==p),sum(1 for z in c if z[1]==p)) for p in P4),np.average([z[4] for z in c],weights=[z[6] for z in c]),np.average([z[5] for z in c],weights=[z[6] for z in c])))
c=[z for z in C if not z[0]]; print('90 up: cells %d; choice %d; race %d'%(len(c),sum(z[2] for z in c),sum(z[3] for z in c)))
print('\nby the bat alone (speed x launch matched), went MLB, ours; out at second MLB, ours; under 90 mph')
for p in P4:
    a,b=[d[(d.end==p)&(d.ev<90)] for d in (m,o)]; w=mix(a,b,bat); print('  %-7s went %.1f, %.1f (%.1f); out %.1f, %.1f (%.1f); out of 100 gone %.1f, %.1f'%((nm[p],)+(lambda x,y:(x[0],y[0],np.hypot(x[1],y[1])))(pc(a,W1),pc(b,W1,w))+(lambda x,y:(x[0],y[0],np.hypot(x[1],y[1])))(pc(a,O2),pc(b,O2,w))+(pc(won(a),O2)[0],pc(won(b),O2,w[b.went.values])[0])))
