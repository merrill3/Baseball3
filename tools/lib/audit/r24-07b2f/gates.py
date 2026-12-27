# 7b2f, 1.6: the brief's own map (written directions, bases empty, -15 to 13, 80 mph up) with the second baseman where Savant has him against right-handers; where low balls down the lines are picked up; and grounders' shares by direction, ours against MLB's written and tracked ones.   python3 -W ignore gates.py
from lib import *; from direct import one,sm; import glob; from multiprocessing import Pool
s=lambda v,k='%4.0f':' '.join(k%x if x==x else '   .' for x in v)
if __name__=='__main__':
    L=mlb(); f=lambda d:d[d.y.isin((2024,2025))&(d.b==0)&d.la.between(-15,13)&(d.ev>=80)&d.R]; g=lambda d:(100.*d.out).groupby(pd.cut(d.p,D,labels=False)).mean().reindex(range(16)); M=g(f(L)); print('right-handers, written directions; from',s(D[:-1])); print('MLB written ',s(M))
    for n,t in (('g','spot at 10  '),('s2bW','spot at 6.4 ')): G=g(f(ours(n,L)))-M; print('gap,',t,s(G,'%+4.0f'),'| steps past 7: %d, mean %.1f'%((G.abs()>7).sum(),G.abs().mean()))
    O=ours('g',L); O['rr']=np.hypot(O.x,O.y_); h=lambda d:d[d.y.isin((2024,2025))&(d.b==0)&(d.la<14)&(d.pos>=7)&(d.h>0)]
    print('\nhits an outfielder has, launch under 14: feet from home where picked up (20 50 80 %), and doubles up of 100, MLB | ours')
    for R in (True,False):
        for a,b in ((-46,-42),(-42,-38),(-38,-32),(32,38),(38,42),(42,46)):
            m,o=h(L),h(O); m=m[(m.R==R)&m.p.between(a,b)]; o=o[(o.R==R)&o.sp.between(a,b)]; print('%s %4d to %3d  %s  %3.0f (%d) | %s  %3.0f (%d)'%('R' if R else 'L',a,b,s(np.quantile(m.far,[.2,.5,.8])),100*(m.h>1).mean(),len(m),s(np.quantile(o.rr,[.2,.5,.8])),100*(o.h>1).mean(),len(o)))
    with Pool(4) as P: o=pd.concat(P.map(one,[q for v in range(104,108) for q in sorted(glob.glob('/root/w/r2/g-%d/pitches-*'%v))]))
    o['p']=sm(o.spray.values); a=pd.read_pickle('/root/w/oaa.pkl'); T=plays(); T=T[T.ev>=80]; T3=plays(y=(2026,)); T3=T3[T3.ev>=80]; b=pd.read_pickle('/root/w/b.pkl'); b=b[(b.la<10)&(b.ev>=80)&b.pos.between(3,9)]; H=lambda v:np.histogram(v,np.arange(-48,49,8))[0]; tv=lambda x,y:50*np.abs(H(x)/H(x).sum()-H(y)/H(y).sum()).sum()
    print('\ngrounders 80+ mph in the wrong place, of 100 (steps of 8 degrees; pitcher\'s balls out of MLB, in ours)')
    for R in 'RL': w,t,z=b[(b.stand==R)&(b.y<2026)].p,T[T.side==R].dp,o[o.stand==R].p; print(R,'ours to written %.1f, ours to tracked %.1f, written to tracked %.1f, tracked 2024-25 to 2026 %.1f'%(tv(z,w),tv(z,t),tv(w,t),tv(t,T3[T3.side==R].dp)))
