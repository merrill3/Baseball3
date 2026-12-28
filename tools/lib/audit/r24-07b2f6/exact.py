# 7b2f6f (583): was it my ruler? Ours' feet aside read exactly against the ruler's reading of ours, MLB's by its side (Lateral: nearly exact; In: the angle from the cells); shares by feet, percentiles, stops close to him, and the shift at equal seconds with ours exact.   python3 -W ignore exact.py ARM-3 [YEARS=2026]
from sec import *; E_=[0,2.5,5,7.5,10,15,20,25,30,40]; m=mlbj(); W=[.25,.5,.75,.9]; print(YR)
G2={n:ourj(g) for n,g in G_.items()}; h=lambda v,w,n:np.histogram(np.abs(v),E_,weights=w)[0]*100/n
for p in (5,6,4):
    x=m[m.pos==p]; print(PN[p],'MLB ruler            of 100 %s | 25 50 75 90 %s | "In" %.0f of 100'%(f5(h(x.own,x.w,x.w.sum())),f5(wq(x.own.abs(),x.w,W)),100*x.w[x.way=='In'].sum()/x.w.sum()))
    for n,o in G2.items(): y=o[o.pos==p]; [print('   ours %-13s %-6s of 100 %s | %s | "In" %.0f'%(n,c,f5(h(y[c],y.w,len(y))),f5(wq(y[c].abs(),y.w,W)),100*(y.way=='In').mean())) for c in ('own','true')]
    for c,z in (('In',x[x.way=='In']),('Lateral',x[x.way!='In'])): print('     MLB %-8s ruler %s | cells %s'%(c,f5(wq(z.own.abs(),z.w,W)),f5(wq(z.cells.abs(),z.w,W))))
    y=G2['by direction']; y=y[(y.pos==p)]; [print('     ours %-8s ruler %s | exact %s | cells %s'%(c,*[f5(wq(z[k].abs(),z.w,W)) for k in ('own','true','cells')])) for c,z in (('In',y[y.way=='In']),('Lateral',y[y.way!='In']))]
print('stops of 100 within 5 ft: MLB ruler; ours by the ruler, exact (nearest)'); 
for p in (5,6,4): k=lambda d,c:100*np.average(*(lambda z:(z.st,))(d[(d.pos==p)&(d[c].abs()<5)]),weights=d[(d.pos==p)&(d[c].abs()<5)].w); o=G2['to the nearest']; print('  %s %.0f; %.0f, %.0f'%(PN[p],k(m,'own'),k(o,'own'),k(o,'true')))
print('feet farther at equal seconds (error): ours by the ruler | ours exact | exact, MLB\'s and ours\' Lateral plays and balls got by only; by direction, nearest')
for p,s,n in SD:
    r=[]
    for o in G2.values():
        e=o.assign(own=o.true); lat=lambda d:d[(d.way!='In')|(d.st==0)]
        for a,b in ((m,o),(m,e),(lat(m),lat(e))): x,y=cut(a,p,s,(85,130)),cut(b,p,s,(85,130)); u,ue=eq(x,y,s); r.append('%+.1f (%.1f)'%(u,ue()))
    print('  %-9s %s || %s'%(n,' | '.join(r[:3]),' | '.join(r[3:])))
