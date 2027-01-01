# 7b2f43 part 0: who has the low ball by the bat alone; direction's part; the pick-up feet. Full rows in out/part0.txt, the short ones on screen.   python3 -I -W ignore part0.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib43 import *
proof(); m=M(); o=O(m); F=open(H_+'/out/part0.txt','w'); print('low balls: MLB %d, t14 %d'%(len(m),len(o))); J=lambda v:' '.join('%.1f'%x for x in v)
def row(a,b,tag,w='w'):
    s='%-22s n %6d %6d'%(tag,len(a),len(b))
    F.write('\n'+s+'\n')
    for j,nm in enumerate(MEN):
        x,z,u=sh(a,a.who==j),sh(b,b.who==j),sh(b,b.who==j,'wd'); g=z[0]-x[0]; st='*' if abs(g)>max(3.4,2*np.hypot(x[1],z[1])) else ''
        F.write('  %-8s MLB %.1f (%s; %.1f) t14 %.1f (%s; %.1f) gap %+.1f%s, on MLB\'s strips %+.1f\n'%(nm,x[0],J(x[2]),x[1],z[0],J(z[2]),z[1],g,st,u[0]-x[0])); s+=' | %s %.1f %+.1f%s (%+.1f)'%(nm,x[0],g,st,u[0]-x[0])
    return s
print('each man: MLB, gap of t14 (* past two errors and 3.4), gap on MLB\'s strips')
for l in range(3):
    print(row(m[m.l==l],o[o.l==l],LB[l]))
    for e in range(3): print(row(m[(m.l==l)&(m.e==e)],o[(o.l==l)&(o.e==e)],' '+EB[e]))
a,b=m,o; print(row(a,b,'all low'))
F.write('\nby strip\n')
for l in range(3):
    for s in range(5):
        r=row(m[(m.l==l)&(m.s==s)],o[(o.l==l)&(o.s==s)],LB[l]+' '+SB[s]); 
        if l==0: print(r.split(' | 2B')[0])
print('feet where the infield had it, 10th 50th 90th: MLB (years\' medians), t14 (seasons\')')
for l in range(3):
    for e in range(3):
        x,z=[d[(d.l==l)&(d.e==e)&(d.who<6)] for d in (m,o)]; z=z[z.ft>0]; t='%-22s MLB %s (%s) t14 %s (%s)'%(LB[l]+' '+EB[e],J(qt(x.ft,x.w)),J([x.ft[x.y==y].median() for y in sorted(x.y.unique())]),J(qt(z.ft,z.w)),J([qt(z.ft[z.y==y],z.w[z.y==y])[1] for y in SE])); print(t); F.write(t+'\n')
x=m[(m.who==1)&(m.l==0)]; print('MLB catchers, feet, under -35: n %d, past 40 ft %.1f of 100 (years %s), 10 50 90 %s; all low balls: n %d, past 40 %.1f, 90th %.1f'%(len(x),100*(x.ft>40).mean(),J([100*(x.ft[x.y==y]>40).mean() for y in sorted(x.y.unique())]),J(qt(x.ft,x.w)),(m.who==1).sum(),100*(m.ft[m.who==1]>40).mean(),qt(m.ft[m.who==1],m.w[m.who==1])[2]))
