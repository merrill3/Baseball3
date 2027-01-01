# 7b2f55: part 2, after part1cd.py (its s55.pkl).   python3 -I -W ignore part2.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from part1cd import *
p=Out('part2.txt'); S=pd.read_pickle(W+'s55.pkl'); M5=S['MLB']; A=arms(); A=A[A.n>=75]; pg={q:np.average(A.mph[A.pos==q],weights=A.n[A.pos==q]) for q in (4,5,6)}
c=lambda d:d.man.astype(int)*10+np.digitize(d.ev,[75,95])*2+np.digitize(d.la,[-10]); M5['c']=c(M5); M5['fl']=fly(M5.d,M5.man.map(pg))
al=mlb55(); al=al[al.tb.notna()&al.v.notna()]; reg={l:np.polyfit(al.v[al.L==l],al.tb[al.L==l],2) for l in (0,1)}; p('MLB page seconds at 25, 27.5, 30 ft/s: left %s right %s; ours page-like %s, %s'%tuple(' '.join('%.2f'%x for x in y) for y in (np.polyval(reg[1],[25,27.5,30]),np.polyval(reg[0],[25,27.5,30]),[clk(x)+.525-.0345*(x-27.5)-.12 for x in (25,27.5,30)],[clk(x)+.525-.0345*(x-27.5) for x in (25,27.5,30)])))
H1={(q,e):even(M5[(M5.man==q)&(np.digitize(M5.ev,[75,95])==e)],'m',B=8) for q in (4,5,6) for e in (0,1,2)}; HQ={q:even(M5[M5.man==q],'m',B=8) for q in (4,5,6)}
ref={}
for k,g in M5.groupby('c'): f=lambda v:np.average(v,weights=g.w); ref[k]=[*wq(g.r.values,g.w.values,(10,90)),f(g.t0),f(g.fl),f(g.tb)]
for arm in ('t16f','k75'):
    d=S[arm]; d['c']=c(d); R=np.array([ref[k] for k in d.c]); d['in']=(d.r>=R[:,0])&(d.r<=R[:,1]); n=d['in']; p('%s: nobody on, second short third, had between MLB\'s 10th and 90th: %d of %d; hits %.1f of 100 (MLB, same band: %.1f)'%(arm,n.sum(),len(d),100*d.hit[n].mean(),100*np.average(M5.hit[(M5.r>=M5.c.map(lambda k:ref[k][0]))&(M5.r<=M5.c.map(lambda k:ref[k][1]))],weights=M5.w[(M5.r>=M5.c.map(lambda k:ref[k][0]))&(M5.r<=M5.c.map(lambda k:ref[k][1]))])))
    p('   of the hits: knocked down %.1f, not thrown to first or carried %.1f of 100'%(100*(d.k6[n&d.hit]==1).mean(),100*((d.k6!=1)&d.sp.isna())[n&d.hit].mean()))
    R=R[(n&d.sp.notna()).values]; z=d[n&d.sp.notna()].copy(); e=np.digitize(z.ev,[75,95]); z['e']=e; h=np.array([H1[q,x][0][0] for q,x in zip(z.man,e)]); z['h']=h; mt=np.where(z.L==1,np.polyval(reg[1],z.v),np.polyval(reg[0],z.v)); z['lost']=z.t1-z.tb
    z['batter']=mt-z.tb; z['ball']=z['T0']-R[:,2]; z['length']=fly(z.dth,z.man.map(pg))-R[:,3]; z['throw']=z.flt-fly(z.dth,z.man.map(pg)); z['hands']=z.t1-z['T0']-z.flt-h; z['spare']=-(R[:,4]-R[:,2]-R[:,3]-h); z['runner']=R[:,4]-mt; z['dv']=.6*z.dive; PS=['spare','runner','batter','ball','length','throw','hands']
    assert abs(z.lost-z[PS].sum(axis=1)).max()<1e-6
    p('   '+arm+': seconds lost (+ late) = '+' + '.join(PS)+'; then the hands spent as constant, run, dive, fumble, waiting for the bag; MLB h')
    for nm,t in (('hits',z[z.hit]),('all thrown',z)):
        for q in (0,4,5,6):
            for x in (-1,0,1,2):
                u=t[((t.man==q)|(q==0))&((t.e==x)|(x<0))]
                if len(u)<30: p('  ',arm,nm,NM.get(q,'three'),x,'few',len(u),show=False); continue
                r=u.up-u['T0']-u.dv-u.fum; w=u.t1-u.up-u.xfer-u.ran+u.hurry-u.flt
                p('   %s %s %-6s %-5s n %d: lost %.2f (se %.3f) = %s; hands %.2f: %.2f %.2f %.2f %.2f %.2f; h %.2f'%(arm,nm,NM.get(q,'three'),'all' if x<0 else EB[x][0],len(u),u.lost.mean(),u.lost.std()/len(u)**.5,' '.join('%+.2f'%u[k].mean() for k in PS),(u.hands+u.h).mean(),u.xfer.mean(),u.ran.mean(),u.dv.mean(),u.fum.mean(),w.mean(),u.h.mean()),show=(q==0 or x<0) and arm=='k75')
    P=lambda l:100*(1/(1+np.exp(l/.07)))
    for q in (0,4,5,6):
        u=z[(z.man==q)|(q==0)]; p('   %s on paper, hits of 100 thrown, %s: as it is %.1f; played %.1f; with the batter at MLB\'s %.1f; throw at the page\'s %.1f; hands less their mean gap %.1f; no fumble %.1f; no run cost %.1f'%(arm,NM.get(q,'three'),*[100-P(l).mean() for l in (u.lost,)],100*u.hit.mean(),*[100-P(l).mean() for l in (u.lost-u.batter,u.lost-u.throw,u.lost-u.hands.mean(),u.lost-u.fum,u.lost-u.ran)]))
p('errors on MLB h: '+'; '.join('%s %s %.3f'%(NM[q],EB[x][0],H1[q,x][1][0]) for q,x in H1)+'; by man '+' '.join('%.2f+-%.3f'%(HQ[q][0][0],HQ[q][1][0]) for q in HQ))
