# 7b2f52 (720), part 1: where each man has the ball, today's game and t16f, then under the two re-weightings.   python3 -I -W ignore part1.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib52 import *
m=prep(M(),1); D={a:prep(O(a),0) for a in ('off','t16f')}; W1={}; W2={}; F=open(OUT+'part1.txt','w')
t=m[m.man.between(3,6)]; print('MLB tracked, of 100 balls had:',' '.join('%s %.0f'%(n,100*t[t.man==p].trk.mean()) for p,n in MEN[:4]),'| hits',' '.join('%.0f'%(100*t[(t.man==p)&t.hit].trk.mean()) for p,_ in MEN[:4]),'| ran back, of tracked %.1f'%(100*(t[t.trk].way=='Back').mean()))
for a,o in D.items():
    W1[a],l1=rew1(m,o); W2[a],l2=rew2(m,o,W1[a]); print(a,'low balls',len(o),'MLB',len(m),'| MLB share in cells we have none of: bat %.2f, start %.2f of 100 | balls worth after: %.0f, %.0f'%(100*l1,100*l2,W1[a].sum()**2/(W1[a]**2).sum(),W2[a].sum()**2/(W2[a]**2).sum()))
SETS=[('MLB',m,m.w.values)]+[x for a in D for x in ((a,D[a],np.ones(len(D[a]))),(a+' bat',D[a],W1[a]),(a+' bat+start',D[a],W2[a]))]
Q=(10,25,50,75,90)
def yrs(d): return sorted(d.y.unique())
for p,n in MEN:
    for s in (0,1,'all'):
        for l in (None,0,1):
            for sp,lo_,hi in SPD:
                print('== %s | %s | %s | %s'%(n,'all' if s=='all' else STN[s],{None:'both',0:'RHB',1:'LHB'}[l],sp),file=F)
                for nm,d,w in SETS:
                    if p==1 and nm.endswith('start'): continue
                    k=((d.man==p)&(d.st==s if s!='all' else True)&(d.L==l if l is not None else True)&(d.ev>=lo_)&(d.ev<hi)).values&(w>0); x=d[k]; v=w[k]
                    if len(x)<60: print('  %-16s too few %d'%(nm,len(x)),file=F); continue
                    f=lambda c:' '.join('%.0f'%z for z in wq(x[c].values,v,Q))+' (50th by year '+' '.join('%.0f'%wq(x[c].values[x.y==y],v[x.y==y],(50,))[0] for y in yrs(x))+')'; z='  %-16s n%6d feet %s | bearing %s'%(nm,len(x),f('r'),f('b'))
                    if p in (4,6): B=k; z+=' | of 100 had: '+' '.join('%s:%.1f'%(g,share(d,w,((d.d2>=g0)&(d.d2<g1)).values,B)[0]) for g,g0,g1 in (('<8',0,8),('8-15',8,15),('15-22',15,22),('22-30',22,30),('30-45',30,45),('45+',45,999)))
                    if p==5: z+=' | 135+ ft from first %.1f'%share(d,w,(d.d1>=135).values,k)[0]
                    print(z,file=F)
# the named rows
G=open(OUT+'named.txt','w')
def both(*a): print(*a); print(*a,file=G)
def row(t,q,b):
    r=[share(d,w,np.asarray(q(d)),np.asarray(b(d))&(w>0)) for _,d,w in SETS]; both(t+' | MLB '+fr(r[0])+' | '+' | '.join('%s %s%s'%(SETS[i][0],fr(r[i]) if i in (1,4) else '%.1f e%.1f'%r[i][:2],star(r[i],r[0])) for i in range(1,len(r))))
for s in (1,0,'all'):
    S=(lambda d,s=s:(d.st==s) if s!='all' else d.st>=0); T='all' if s=='all' else STN[s]
    row('under 15 ft of second, of 100 balls second and short had, '+T,lambda d:d.d2<15,lambda d:d.man.isin([4,6])&S(d))
    row('   of 1,000 low balls /10, '+T,lambda d:(d.d2<15)&d.man.isin([4,6]),lambda d:S(d)&(d.had|~d.had))
    for p in (4,6): row('   %s, under 15'%dict(MEN)[p],lambda d:d.d2<15,lambda d:(d.man==p)&S(d))
    row('third, 135 ft up from first, of 100 had, '+T,lambda d:d.d1>=135,lambda d:(d.man==5)&S(d))
    for l in (0,1): row('   '+'RL'[l]+'HB',lambda d:d.d1>=135,lambda d:(d.man==5)&S(d)&(d.L==l))
# 719's own way: written places, both clubs on the written grid
mm=M(); mm=mm[~mm.caught.astype(bool)]; mm=mm.assign(st=state(mm)); k=(mm.st==1)&mm.man.isin([4,6])&~mm.of; w=np.hypot(mm.x,mm.z-B2)[k]; tr=m.trk[k.values[:len(m)]] if len(k)==len(m) else None
both('MLB written, same balls (first only): under 15 %.1f of 100, under 8 to every 100 at 30-45 %.1f; on tracked ones only %s'%(100*(w<15).mean(),100*(w<8).sum()/((w>=30)&(w<45)).sum(),'%.1f'%(100*(w[tr]<15).mean()) if tr is not None else '-'))
for nm,d,w in SETS: k=((d.st==1)&d.man.isin([4,6])).values; f=lambda a,b:w[k&((d.d2>=a)&(d.d2<b)).values].sum(); both('  %-16s under 8 / 8-15 to every 100 at 30-45 (tracked): %.1f %.1f'%(nm,100*f(0,8)/f(30,45),100*f(8,15)/f(30,45)))
