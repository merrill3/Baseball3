# 7b2f9 (651), part 7: outs of 100 (had or charged) by feet to go, seconds, and way he had to go, on squares, both sides alike.   python3 -I -W ignore cells7.py ARM ..
import sys; V=sys.argv[1:]; sys.path.insert(0,'.'); sys.argv=['x','RULE=fit']; import seas7; from seas7 import *
def prep(z,mlb_):
    r=np.random.default_rng(2); u=lambda:r.uniform(-7.5,7.5,len(z)); a,b=((z.stx,z.sty),(z.tx,z.ty)) if mlb_ else ((z.csx,z.csy),(z.cx,z.cy)); sx,sy,x,y=a[0]+u(),a[1]+u(),b[0]+u(),b[1]+u(); q=np.hypot(sx,sy); f=((x-sx)*sy-(y-sy)*sx)/q; i=-((x-sx)*sx+(y-sy)*sy)/q; R=np.hypot(x,y).values; tb=tball(z.ev,z.la); k=np.clip((R-40)/5,0,37.99); n=np.arange(len(z)); l=k.astype(int); t=tb[n,l]+(k-l)*(tb[n,l+1]-tb[n,l])
    return z.assign(go=np.hypot(f,i).values,way=np.select([(i>abs(f)).values,(-i>abs(f)).values,(f<0).values],['in','back','to third'],'to first'),t=t,out=((z.hit==0)&(z.err==0))*1.,w=z.w if 'w' in z else 1.)
M=prep(weigh(their()),1); G=((0,10),(10,20),(20,30),(30,45)); T=((0,1.),(1.,1.4),(1.4,1.8),(1.8,2.3),(2.3,9))
for a in V:
    O=prep(our(a,seed=10),0); print('OUTS OF 100, MLB; %s (less MLB\'s, error). Rows: way and feet to go; columns: the ball\'s seconds to the place, under 1.0, 1.0 1.4 1.8, 2.3 up'%a)
    for w in ('to third','to first','in','back'):
        for g in G:
            s='  %-9s %2d to %2d ft '%(w,*g)
            for t in T:
                m,o=[z[(z.way==w)&(z.go>=g[0])&(z.go<g[1])&(z.t>=t[0])&(z.t<t[1])] for z in (M,O)]
                if min(len(m),len(o))<60: s+='        .         '; continue
                x,y=100*np.average(m.out,weights=m.w),100*o.out.mean(); s+='%4.0f;%3.0f (%+3.0f %3.1f)  '%(x,y,y-x,(x*(100-x)/len(m)+y*(100-y)/len(o))**.5)
            print(s)
    print('  by infielder and way, 20 ft up to go:'); 
    for p in (5,6,4,3): print('   %s '%PO[p],'  '.join('%s %.0f; %.0f (%+.0f)'%(w,x,y,y-x) for w in ('to third','to first','in','back') for m,o in [[z[(z.pos==p)&(z.way==w)&(z.go>=20)] for z in (M,O)]] if min(len(m),len(o))>60 for x,y in [(100*np.average(m.out,weights=m.w),100*o.out.mean())]))
