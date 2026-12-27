# Part 3's own rows on played seasons: the twelve steps, soft balls, the bat's direction, bat and exit speed by it, hits by sixth.   python3 read.py "SEEDS" ARM ..
from lib7e import *; SE=sys.argv[1].split(); D12=np.linspace(-45,45,13); BA=[-60,-14,-6,1,8,15,60]; B5=[-60,-10,-2,6,14,60]; Q5=[.05,.2,.5,.8,.95]
F={'MLB':have(big()),'MLB26':have(big((2026,)))}
for a in sys.argv[2:]: 
    d=our(*['/root/w/r2/%s-%s.f32'%(a,s) for s in SE])
    d=d[~d.bat_speed.isna()]; d['ad']=S['per']*(d.front-28.8)+S['foot']*d.ins+S['mean'] if a=='now' else d.ad; F[a]=d
def base(q): return q[q.fair&q.p.notna()]
tab={}
for n,d in F.items():
    f=base(d); a=f[(f.ev>=98)&f.la.between(18,36)]; s=lambda lo,hi:100*(lambda k:(k.p<-30).mean())(f[(f.ev>=lo)&(f.ev<hi)&f.la.between(20,40)]); t=100*np.histogram(a.p,D12)[0]/len(a); tab[n]=t
    print('%-6s past 30: 98 up %.2f (error %.2f) | 80 86 92 98 104: %s | 86-98 %.1f | twelve %s sd %.1f | bat dir sd %.2f, middle %.2f | fair of touched %.2f'%(n,s(98,130),100*np.sqrt(.06*.94/((f.ev>=98)&f.la.between(20,40)).sum()),T([s(80,86),s(86,92),s(92,98),s(98,104),s(104,130)]),s(86,98),T(t),a.p.std(),a.ad.std(),(S['bat']*a.ad+S['inside']*a.ins).std(),100*len(f)/len(d)))
for n in F: print('%-6s twelve less MLB 2025-line'%n,T(tab[n]-np.array([1.7,3.2,5.5,7.3,9.1,10.2,11.2,10.6,10.8,11.1,10.5,8.9])))
for v,nm in (('bat_speed','bat speed'),('ev','exit speed')):
    print(nm,'by the bat\'s direction',B5,'5 20 50 80 95, fair balls, launch 0 to 45; R | L; ours less MLB')
    for n,d in F.items():
        f=base(d); f=f[f.la.between(0,45)]; q=lambda x,R_:np.array([x[(x.ad>=u)&(x.ad<w)&(x.R==R_)][v].quantile(Q5).values for u,w in zip(B5,B5[1:])]); z=[q(f,R_) for R_ in (True,False)]
        if n=='MLB': M=z
        print('  %-6s'%n,' | '.join(' / '.join(T(r-(0 if n=='MLB' else m_),5) for r,m_ in zip(zz,mm)) for zz,mm in zip(z,M)))
