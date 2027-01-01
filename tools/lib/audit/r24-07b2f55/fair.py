# 7b2f55: chosen after part 2: the hands gap with one instrument on both sides (ours' even point less MLB's, latent.py's fit), and hits of 100 beside it.   python3 -I -W ignore fair.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from latent import *
p=Out('fair.txt'); S=pd.read_pickle(W+'s55.pkl')
def one(j):
    q,e=j; f=lambda d:d[(d.man==q)&((e<0)|(np.digitize(d.ev,[75,95])==e))]; X={k:f(d) for k,d in S.items()}; s='%-6s %-5s hits of 100 MLB %.1f'%(NM[q],'all' if e<0 else EB[e][0],100*np.average(X['MLB'].hit,weights=X['MLB'].w)); m,me=lev(X['MLB'],8)
    for a in ('t16f','k75'):
        x=X[a]; o,oe=lev(x,8); G=[lat(x.m,~x.hit,x.w,s=z)[0]-lat(X['MLB'].m,~X['MLB'].hit,X['MLB'].w,s=z)[0] for z in (.1,.3)]; G2=[lat(x.m,~x.hit,x.w,top=z+.0)[0]-lat(X['MLB'].m,~X['MLB'].hit,X['MLB'].w,top=z)[0] for z in (.94,.98)]
        t=x[x.sp.notna()]; s+=' | %s %.1f; hands over MLB\'s %+.2f +-%.2f [%s]; spent less its own even point %+.2f; fumbled %.1f, run s %.2f'%(a,100*x.hit.mean(),o[0]-m[0],np.hypot(me[0],oe[0]),' '.join('%+.2f'%g for g in G+G2),t.sp.mean()-o[0],100*(t.fum>0).mean(),t.ran.mean())
    return s
with Pool(4) as P: [p(r) for r in P.map(one,[(q,e) for q in (4,5,6) for e in (-1,0,1,2)],chunksize=1)]
for k,d in S.items():
    t=d[d.hit]; p(k,'share of hits by speed band:',' '.join('%.2f'%(d.w[d.hit&(np.digitize(d.ev,[75,95])==e)].sum()/d.w[d.hit].sum()) for e in (0,1,2)),'; hits with launch under -20, of 100 such balls: %.1f; -20 up: %.1f'%tuple(100*np.average(d.hit[z],weights=d.w[z]) for z in (d.la<-20,d.la>=-20)))
    if k!='MLB': h=d[d.hit&d.sp.notna()]; p('  ',k,'hits thrown to first: fumbled %.1f of 100; lost by under .1, .2, .3 s: %s'%(100*(h.fum>0).mean(),' '.join('%.0f'%(100*((h.t1-h.tb)<z).mean()) for z in (.1,.2,.3))),'; unfumbled: median lost %.2f'%(h.t1-h.tb)[h.fum<=0].median(),'; unfumbled hits of 100 had: %.1f'%(100*(h.fum<=0).sum()/len(d)))
