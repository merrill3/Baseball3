# 7b2r4b (566): the batter's second as the game plays it (no luck added), MLB > the build > ours; + the seconds that would match; with the build's one pick-up (.33) and with one that grows with exit speed (KS: s at 85 mph, s more a 10 mph, chosen on two-out singles of 24-25 only). By launch, lines and gaps. Then first to third and second to home by outs the same way.   python3 -W ignore second66.py TOSS KS
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2r4'); ARG=sys.argv[1:] or ['g4x','.30','.08']; sys.argv=[sys.argv[0]]
import all61,build61; from build61 import *
T=ARG[0]; K0,K1=float(ARG[1]),float(ARG[2]); QF=pd.read_pickle('/root/w9/q-%s.pkl'%T)
all61.pd=type('p',(),dict(read_pickle=staticmethod(lambda f:QF),concat=pd.concat))
grow=lambda x:np.clip(K0+K1*(x.ev.values-85)/10,0,.8)
def cell(ys):
    x=frame(ys,'b2'); b=new(x); V=dict(b=b,g=b-.33+grow(x),o=spare(x,P0)); s='\n%s, the batter to second: MLB > the build, seconds that match > with a growing pick-up, seconds that match > ours'%(ys,)
    R=lambda d,D,t=.121,e=.17:d.rate(curves(D,.001,e,t,0,.01))[0]
    for t,lo,hi in (('under 10',-90,10),('10 to 20',10,20),('20 up',20,90),('all',-90,90)):
        s+='\n  %-9s'%t
        for n,m in (('lines',x.p.abs()>=38),('gaps',x.p.abs().between(12,38,inclusive='left')),('center',x.p.abs()<12),('all',x.w>0)):
            m=m&x.la.between(lo,hi,inclusive='left'); z=x[m]
            if z.id.nunique()<60: continue
            t0=100*z.groupby('id').tried.first().mean(); r=[]
            for v in 'bg':
                d=Data(z.assign(m=V[v][m.values])); a,c=-2.,2.
                for _ in range(16): q=(a+c)/2; a,c=(q,c) if R(d,q)<t0 else (a,q)
                r+=[R(d,0),a]
            s+=' | %s %d: %.0f > %.0f %+.2f > %.0f %+.2f > %.0f'%(n,z.id.nunique(),t0,*r,R(Data(z.assign(m=V['o'][m.values])),0,.08,.14))
    return s
def runs(a):
    ys,k=a; x=frame(ys,k); s='\n%s %-26s'%(ys,NAME[k]); L=build61.LUCK; build61.LUCK=lambda k:.001; N=build61.new
    for o in range(3):
        z=x[x.outs==o]; m=100*z.groupby('id').tried.first().mean(); b=told(z,k,o,.2,.5,.3); build61.new=lambda q:N(q)-.33+grow(q); g=told(z,k,o,.2,.5,.3); build61.new=N; s+=' | %d out %.0f > %.0f > %.0f > %.0f'%(o,m,b[0],g[0],told(z,k,o,.2,.5,.3,True)[0])
    build61.LUCK=L; return s
if __name__=='__main__':
    Y=((2024,2025),(2026,))
    with Pool(4) as p: a=p.map_async(cell,Y); b=p.map(runs,[(y,k) for y in Y for k in ('s13','s2h','d1h')]); print(T,''.join(a.get())); print('\nMLB > the build > with a growing pick-up > ours',''.join(b))
