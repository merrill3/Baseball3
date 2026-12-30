# 7b2f27, 1c and part 2: seconds at second, and our legs.   python3 -I -W ignore part2.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib27 import *
m,o=sets(); o=o[(o.inf==1)&(o.tb2>0)].copy(); w,x=go(o); print('worked again at 0, actual: went and out at second of 100, by man: '+' | '.join('%s %.1f %.1f, %.1f %.1f'%(nm[p],100*w[o.end==p].mean(),100*x[o.end==p].mean(),100*o.chose[o.end==p].mean(),100*o.out2[o.end==p].mean()) for p in (3,4,5,6,1,2)))
def solve(z,t,k):
    c=z.out2.mean()-go(z)[1].mean(); f=lambda d:go(z,**{k:d})[1].mean()+c-t   # c: what wild throws and scoring take, held
    try: return brentq(f,-1.5,2.5)
    except ValueError: return np.nan
print('\nseconds for MLB\'s outs at second: A the ball later (MLB years) error; B the bar higher; then out of 100 gone: MLB (error), ours, A, B')
for ps,n in [((p,),nm[p]) for p in (3,4,5,6,1,2)]+[(P4,'the four')]:
    for (l,h),t in (((0,200),'all'),((0,90),'under 90'))+tuple(zip(EV,en)):
        a=m[m.end.isin(ps)&(m.ev>=l)&(m.ev<h)]; b=o[o.end.isin(ps)&(o.ev>=l)&(o.ev<h)]
        if len(a)<100 or len(b)<100: continue
        T=pc(a,lambda d:d.out2); U=pc(b,lambda d:d.out2); d=solve(b,T[0]/100,'d'); q=solve(b,T[0]/100,'bar'); ys=[solve(b,v/100,'d') for v in T[2]]; e=np.hypot(T[1],U[1])/100; er=abs(solve(b,T[0]/100-e,'d')-solve(b,T[0]/100+e,'d'))/2; g=pc(won(a),lambda d:d.out2); r=lambda z:100*z[1].sum()/z[0].sum()
        print('  %-9s%-9s A %+.3f (%s) %.3f; B %+.3f; %.1f (%.1f), %.1f, %.1f, %.1f'%(n,t,d,' '.join('%+.2f'%v for v in ys),er,q,g[0],g[1],r(go(b)),r(go(b,d=d)),r(go(b,bar=q))))
print('\nour legs, 10 50 90, balls under 90 mph then all')
for lim in (90,200):
    for p in (3,4,5,6,1,2):
        z=o[(o.end==p)&(o.ev<lim)]; c=z[z.car2==0]; print('  %-8s n %d stop %s; stop to throw %s; feet %s; flight %s; man at the bag %s; ball there %s; runner there %s; margin %s; waits for the man %.0f, carries it %.0f of 100'%(nm[p],len(z),pct(z.T0_),pct(c.rdy-c.T0_),pct(z.td2,f='%.0f'),pct(c.fl),pct(z.cv),pct(z.tb2),pct(z.run),pct(z.mar),100*(c.cv>c.rdy+c.fl+1e-3).mean(),100*z.car2.mean()))
z=o[o.end.between(3,6)]; n=z[z.going==0]; print('runner: off with the pitch %.1f of 100; else feet off at contact %s; starts %s; sprint %s; seconds from contact %s'%(100*z.going.mean(),pct(n.s0,f='%.1f'),pct(n.go),pct(z.spd,f='%.1f'),pct(n.run)))
a=m[m.end.between(3,6)]; q=a[a.r1.notna()]; print('MLB runner on first: sprint %s, mean %.2f (%s) for ours %.2f; known %.0f of 100; left-handed pitcher %.0f of 100'%(pct(q.r1,f='%.1f'),q.r1.mean(),' '.join('%.2f'%q.r1[q.y==y].mean() for y in Y),z.spd.mean(),100*len(q)/len(a),100*a.lhp.mean()))
print('going, by man: out at second of 100: off with the pitch %.1f, not %.1f; without them A for the four under 90: %+.3f'%(100*z.out2[z.going==1].mean(),100*z.out2[z.going==0].mean(),solve(n[n.ev<90],m[m.end.between(3,6)&(m.ev<90)].out2.mean(),'d')))
