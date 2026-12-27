# A flight told on MLB's own balls, in our parks: homers of 100 fair by year, six directions, launch at 98 to 107, speed; and what our own balls would give; time in the air beside today's.   python3 score.py OURS.fly[,..] NAME=FILE.json ..   (WALL=ft added to every wall, FENCE=ft moved by [line, 26, 12, center] in env)
from lib7d import *; import lib7d as L7; from fork import reps
T=lambda a,w=5,k=1:' '.join('%*.*f'%(w,k,x) for x in a); S1=[15,20,25,30,35,40,50]
M={y:mlb(y) for y in ((2024,2025),(2026,))}; o=ours(*sys.argv[1].split(',')); o=o[o.foul==0]; NO=len(o)*29/30; o=o[o.la.between(12,62)&(o.ev>=80)&(o.park!=MTL)].reset_index(drop=True)
def tell(n,q,R=3):
    A=[]; al=[]
    for y,(d,N) in M.items(): x=aim(d,q); h=np.mean([(z.clear>=0).values for z in reps(x,q,R)],0); A.append((N,h)); 
    d=pd.concat([M[y][0].assign(h=h) for (y,(N,h)) in zip(M,A)],ignore_index=True)
    oo=o.copy(); oo['s0']=o.s0; b=fly(oo,q); oh=(b.clear>=0)*1.; t=(b.t5-o.t0).groupby(pd.cut(o.la,[12,20,30,40,50,62],labels=False)).mean() if 't0' in o else [0]; turn=(b.dir5-o.d0)[b.clear<0].groupby(pd.cut(o.p,D6,labels=False)).mean() if 'd0' in o else [0]
    print('%-8s MLB\'s balls 24-25 %.2f, 26 %.2f, all %.2f (MLB 4.44 4.45) | our own %.2f'%(n,*[100*h.sum()/N for N,h in A],100*sum(h.sum() for N,h in A)/sum(N for N,h in A),100*oh.sum()/NO)); 
    for nm,g in (('24-25',d[d.y<2026]),('26',d[d.y==2026])):
        q_=g[(g.ev>=98)&g.la.between(20,40)]; c=pd.cut(q_.p,D6,labels=False); z=g[g.ev.between(98,107)]; c2=pd.cut(z.la,S1,labels=False); v=g[g.ev>=86]; c3=pd.cut(v.ev,[86,95,98,101,104,107,125],labels=False); r=lambda f,c:100*(f.groupby(c).h.mean()-f.groupby(c).hr.mean())
        print('    %-5s ours less MLB: directions'%nm,T(r(q_,c)),'| launch',T(r(z,c2)),'| speed 86 95 98 101 104 107',T(r(v,c3)))
    k=(o.ev>=98)&o.la.between(20,40); print('    our balls by direction',T(100*oh[k].groupby(pd.cut(o.p[k],D6,labels=False)).mean()),'| time less today by launch 12 20 30 40 50',T(t,5,2),'| where it comes down less today, by direction',T(turn,5,2)); sys.stdout.flush()
b=fly(o); o['t0']=b.t5; o['d0']=b.dir5
if __name__=='__main__':
    dw=float(os.environ.get('WALL',0)); f=[float(x) for x in os.environ.get('FENCE','0,0,0,0').split(',')]; L7.WA+=dw; L7.FE+=np.interp(np.abs(np.linspace(-45,45,361)),[0,12,26,45],f[::-1]); 
    for a in sys.argv[2:]: n,x=a.split('='); q=dict(Q0,**(json.load(open(x))[n] if x else {})); tell(n,q)
