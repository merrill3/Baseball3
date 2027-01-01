# 7b2pt2 (727), part 5, written AFTER (a) was read: the null pairs joined up (joined and joinedn, beside t16f and t16fn: eight seasons a side), and whether who is on base accounts for the throws to second that move: t16f's rates on joined's own mix of balls and men.   python3 -W ignore who727.py > out/who.txt
import sys; sys.argv=['x']; from lib727 import *; proof('/root/w/s31',ARMS); sys.path.insert(0,M7+'r24-07b2f50'); import lib50
T={a:lib50.T50(a) for a in ARMS}; M=lib50.T50('MLB'); J=lib50.judged(M); m=lambda a,b:((T[a]['lv']+T[b]['lv'])/2,np.hypot(T[a]['er'],T[b]['er'])/2); (x,ex),(y,ey)=m('joined','joinedn'),m('t16f','t16fn'); z=(x-y)/np.hypot(ex,ey); w=np.where(abs(z)>2)[0]
print('eight seasons beside eight: %d of 75 rows past two errors, past three %d, root mean square %.2f'%(len(w),(abs(z)>3).sum(),(z*z).mean()**.5))
for i in w: print('   %-40s MLB %.2f (%.2f) | t16f pair %.2f | joined pair %.2f | %+.1f, %s'%(M['n'][i]+('' if J[i] else ' (read only)'),M['lv'][i],M['er'][i],y[i],x[i],z[i],'toward' if abs(x[i]-M['lv'][i])<abs(y[i]-M['lv'][i]) else 'away'))
O={a:lib50.O48(a) for a in ARMS}; F=lambda p:pd.concat([O[a][O[a].fd&O[a].end.between(3,6)].assign(arm=a) for a in p],ignore_index=True); A,B=F(('t16f','t16fn')),F(('joined','joinedn'))
for d in (A,B): d['ev_']=np.digitize(d.ev,[75,82,90,98,104]); d['ob']=d.bases
print('balls the four field with a force at second, a season: t16f pair %.0f, joined pair %.0f'%(len(A)/8,len(B)/8))
for c,n in (('outs','outs'),('ob','men on, as bits: first 1, second 2, third 4'),('rt','runner on first by thirds of speed')): print('  of 100 such balls, %s: '%n+' | '.join('%s: %.1f, %.1f'%(k,100*(A[c]==k).mean(),100*(B[c]==k).mean()) for k in sorted(set(A[c]))))
if 'rs' in A: print('  runner speed %.2f, %.2f'%(A.rs.mean(),B.rs.mean()))
def std(q,cells,v):
    a,b=A[q(A)],B[q(B)]; r=a.groupby(cells)[v].mean(); n=b.groupby(cells).size(); k=r.index.intersection(n.index); return 100*a[v].mean(),100*(r[k]*n[k]).sum()/n[k].sum(),100*b[v].mean()
print("rate of 100: t16f pair | its rates on the joined pair's mix (of outs; of outs and men on; of outs, men on, speed third, man, exit speed) | joined pair")
for v,n in (('gone','gone to second'),('turn','double plays')):
    for q,l in ((lambda d:d.ev>0,'all'),(lambda d:d.ev>=90,'90 up'),(lambda d:d.rt==1,'middle runner')):
        r=[std(q,c,v) for c in (['outs'],['outs','ob'],['outs','ob','rt','end','ev_'])]; print('  %-15s %-14s %.2f | %s | %.2f'%(n,l,r[0][0],' '.join('%.2f'%k[1] for k in r),r[0][2]))
print('the runner on first going with the pitch, same balls: of 100, t16f pair %.2f, joined pair %.2f; by season %s | %s'%(100*A.going.mean(),100*B.going.mean(),' '.join('%.1f'%(100*q.going.mean()) for _,q in A.groupby(['arm','y'])),' '.join('%.1f'%(100*q.going.mean()) for _,q in B.groupby(['arm','y']))))
se=lambda q,v:100*(q[v].mean()*(1-q[v].mean())/len(q))**.5
for v,n in (('gone','gone to second'),('turn','double plays')):
    for g in (0,1):
        for l,f in (('all',lambda d:d.ev>0),('90 up',lambda d:d.ev>=90)):
            a,b=[d[(d.going==g)&f(d)] for d in (A,B)]; print('  %-15s %-6s runner %s: t16f pair %.2f (%.2f, n %d), joined pair %.2f (%.2f, n %d)'%(n,l,('not going','going')[g],100*a[v].mean(),se(a,v),len(a),100*b[v].mean(),se(b,v),len(b)))
    for l,f in (('all',lambda d:d.ev>0),('90 up',lambda d:d.ev>=90),('middle runner',lambda d:d.rt==1)): r=std(f,['going'],v); print('  %-15s %-14s t16f pair %.2f, its rates on joined\'s share going %.2f, joined pair %.2f'%(n,l,*r))
