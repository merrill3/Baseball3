# 7b2r6 part 3: the named faults on tag-ups, each as an extra on the asking (or the clock) at the same seconds to spare, MLB (catches at the glove) less ours (the zero), each year; and each fault's plays a league season.   python3 -W ignore faults.py > out/faults.txt
from joint import *
Q=[('hbf',[591,592,593,594,595,596,597,598],'/root/w/r632'),('hbf',[603,604,605,606],'/root/w/r632'),('hbf',[619,620,621,622],'/root/w/r619')]
far=lambda d:np.hypot(d.x,d.y_)
T4={'speed, a ft/s over 27.5':lambda d:(d.v-27.5).values,'center':lambda d:(d.pos==8).values*1.,'right':lambda d:(d.pos==9).values*1.,'caught 260 to 300 ft':lambda d:far(d).between(260,300).values*1.,'caught under 260 ft':lambda d:(far(d)<260).values*1.,'running across, 60 to 90 degrees':lambda d:d.ang.between(60,90).values*1.,'ahead by 3 or more':lambda d:(d['diff']>=3).values*1.,'one out':lambda d:(d.outs==1).values*1.}
T3={'one out':T4['one out'],'speed, a ft/s over 27.5':T4['speed, a ft/s over 27.5'],'center':T4['center'],'right':T4['right'],'behind by 3 or more, 4th on':lambda d:((d['diff']<=-3)&(d.inn>=4)).values*1.,'ahead by 3 or more':T4['ahead by 3 or more']}
class FL:   # one base's tag-ups: goes if m + S z + error > ask + a + x c; the race on + U z
    def __init__(s,d,to,x=None): s.d=d; s.to=to; s.m=d.m0.values+.45*d.ramp.values+(.53 if to==4 else 0); fo=d.outs.values.astype(int); s.ask=DC*(np.where(fo==0,.674,-.202) if to==4 else np.where(fo==0,.613,1.282))+(.23+.18*((d['diff']<=-3)&(d.inn>=4)).values if to==4 else .15); s.t=d.tried.values; s.o=d.out.values; s.x=np.zeros((len(d),0)) if x is None else np.column_stack(x)
    def go(s,q):
        M=(s.m)[:,None]+q[1]*G2[None]; g=F((M-(s.ask+q[0]+s.x@q[2:])[:,None])/ER); return g@W2,(g*np.interp(M,MG2,OU))@W2
    def ll(s,q): g,o=s.go(q); L=lambda v:np.log(np.clip(v,1e-6,1)); return np.where(s.t==0,L(1-g),np.where(s.o==1,L(o),L(g-o)))
    def fit(s):
        k=2+s.x.shape[1]; q=np.r_[0.,.3 if s.to==4 else .15,np.zeros(k-2)]; l=s.ll(q); L0=l.sum()
        for _ in range(20):
            G=np.empty((len(l),k))
            for i in range(k): u=q.copy(); v=q.copy(); u[i]+=.02; v[i]-=.02; v[1]=max(v[1],.0); G[:,i]=(s.ll(u)-s.ll(v))/(u[i]-v[i])
            A=G.T@G; st=np.linalg.solve(A+1e-3*np.diag(np.diag(A)),G.sum(0)); t=1.
            while t>.02:
                n=q+t*st; n[1]=max(n[1],.02); l2=s.ll(n)
                if l2.sum()>L0: break
                t/=2
            else: break
            dl=l2.sum()-L0; q,L0=n,l2.sum()
            if dl<.01: break
        return q,np.sqrt(np.diag(np.linalg.inv(A))),L0
OU=outby(.34)
def one(a): w,to,n=a; d=DS[w]; d=d[d.to==to]; T=T4 if to==4 else T3; z=FL(d,to).fit(); q=FL(d,to,[T[n](d)]).fit(); return a,q[0],q[1],q[2]-z[2],z[0]
if __name__=='__main__':
    M=mlbfly(True); DS={'2024':M[M.y==2024],'2025':M[M.y==2025],'24-25':M[M.y<2026],'2026':M[M.y==2026],'all':M,'ours':pd.concat([ourfly(*q) for q in Q],ignore_index=True)}
    with Pool(4) as p: R={x[0]:x for x in p.map(one,[(w,to,n) for w in DS for to,T in ((4,T4),(3,T3)) for n in T],2)}
    for to,T in ((4,T4),(3,T3)):
        print('== %s: asks more, seconds (error), points better than without | MLB less ours, all years, errors'%('third to home' if to==4 else 'second to third'))
        for n in T:
            f=lambda w:R[w,to,n]; a,o=f('all'),f('ours'); d=a[1][2]-o[1][2]; e=np.hypot(a[2][2],o[2][2]); print('  %-34s '%n+' | '.join('%s %+.3f (%.3f) %+.1f'%(w,f(w)[1][2],f(w)[2][2],f(w)[3]) for w in DS)+' || %+.3f (%.3f) %.1f'%(d,e,abs(d)/e))
    print('\n== THE RAW ROWS: tries of 100, outs of 100 tries [chances a league season]: MLB (glove) | ours, 16 seasons | plays a season apart')
    O=DS['ours']; ny,ns=3,16
    def row(n,to,cells):
        a,b=M[M.to==to],O[O.to==to]; tot=0; s=[]; mv=0; lv=100*(b.tried.mean()-a.tried.mean())
        for c,f in cells:
            x,y=a[f(a)],b[f(b)]; dt=100*(y.tried.mean()-x.tried.mean()); N=len(x)/ny; mv+=N*abs(dt)/100; tot+=N*abs(dt-lv)/100; s.append('%s %.1f %.1f | %.1f %.1f (%.1f, %.1f) [%d; ours %d]'%(c,100*x.tried.mean(),100*x.out.sum()/max(1,x.tried.sum()),100*y.tried.mean(),100*y.out.sum()/max(1,y.tried.sum()),100*(x.tried.mean()*(1-x.tried.mean())/len(x))**.5,100*(y.tried.mean()*(1-y.tried.mean())/len(y))**.5,N,len(y)/ns))
        print('  %-24s %.0f plays a season (%.0f with the level taken off)\n      '%(n,mv,tot)+'\n      '.join(s))
    sp=[('under 27',lambda d:d.v<27),('27 to 28.3',lambda d:(d.v>=27)&(d.v<28.3)),('28.3 up',lambda d:d.v>=28.3)]; fi=[(k,lambda d,p=p:d.pos==p) for k,p in (('left',7),('center',8),('right',9))]; de=[('%d to %d'%(a,b),lambda d,a=a,b=b:far(d).between(a,b,inclusive='left')) for a,b in ((180,220),(220,260),(260,300),(300,340),(340,450))]; oo=[('none out',lambda d:d.outs==0),('one out',lambda d:d.outs==1)]
    row('home, speed',4,sp); row('home, field',4,fi); row('home, depth',4,de); row('home, across',4,[('across',lambda d:d.ang.between(60,90)),('else',lambda d:~d.ang.between(60,90))]); row('home, ahead',4,[('ahead 3+',lambda d:d['diff']>=3),('else',lambda d:d['diff']<3)]); row('home, outs',4,oo)
    row('third, outs',3,oo); row('third, field none out',3,[(k,lambda d,f=f:(d.outs==0)&f(d)) for k,f in fi]); row('third, field one out',3,[(k,lambda d,f=f:(d.outs==1)&f(d)) for k,f in fi]); row('third, speed',3,sp); row('third, score',3,[('behind 3+, 4th on',lambda d:(d['diff']<=-3)&(d.inn>=4)),('else',lambda d:~((d['diff']<=-3)&(d.inn>=4)))])
