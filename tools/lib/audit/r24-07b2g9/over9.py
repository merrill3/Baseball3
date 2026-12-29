# 7b2g9 parts 1 and 6 on MLB alone: balls over the TRUE ceiling, each year.   python -I -W ignore over9.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib9 import *
s=swings(); print('touched %d; no launch written, of 100: fouls %s, fair %s'%(len(s),T([100*s.la[(s.yr==y)&(s.r==2)].isna().mean() for y in Y]),T([100*s.la[(s.yr==y)&(s.r==3)].isna().mean() for y in Y]))); D=s[s.la.notna()&s.ev.notna()].copy(); D['u']=D.la-D.aa; D['g']=np.where(D.ex>5,2,np.where((D.u>30)&(D.ex<-5),1,0)); YR=[D.yr.values==y for y in Y]
def sh(k,g=None): return [100*np.mean(k[(j if g is None else j&g)]) for j in YR]
def er(k,g=None):   # the larger of the balls' own error and the three seasons'
    n=len(k) if g is None else g.sum(); p=np.mean(k if g is None else k[g]); return max(100*np.sqrt(p*(1-p)/n),se3(sh(k,g)))
print('### shares over, of 100 touched with a launch: 2024 2025 2026 (error); 630\'s line beside')
for n,g in (('all',np.ones(len(D),bool)),('fouls',D.r.values==2),('fair',D.r.values==3)): print('  %-6s'%n,' | '.join('by %d %s (%.2f)'%(a,T(sh((D.ex>a).values,g),'%.2f'),er((D.ex>a).values,g)) for a in (0,5,10,15,20)),'| old line by 0 5 10:',T([np.mean(sh((D.exold>a).values,g)) for a in (0,5,10)],'%.2f'))
o0,o5=(D.ex>0).values,(D.ex>5).values; F=(D.r==2).values; print('  fouls of 100 over by 0, 5, 10:',' / '.join(T(sh(F,(D.ex>a).values),'%.1f') for a in (0,5,10)),'; of all touched',T(sh(F))); print('  of 100 over by 5 here, also over by 5 on the old line %.1f; of 100 over by 5 there, also here %.1f'%(100*(D.exold[o5]>5).mean(),100*o5[(D.exold>5).values].mean()))
print('### how far past, 5 10 25 50 75 90 95: '+' | '.join('%d %s'%(y,T(D.ex[j&o0].quantile(Q))) for y,j in zip(Y,YR)),'| fouls',T(D.ex[o0&F].quantile(Q)),'| fair',T(D.ex[o0&~F].quantile(Q)))
print('### where: over by 0 (three years; error) ; over by 5 (three years; error)'); fi=lambda c:np.digitize(D[c],D[c].quantile([.2,.4,.6,.8]).values)
for n,k in (('height to 1.7 2.2 2.7 3.2 3.7',np.digitize(D.z,[1.7,2.2,2.7,3.2,3.7])),('side away to in -.7 -.3 .1 .5',np.digitize(D.ins,[-.7,-.3,.1,.5])),('kind 4s si cu sl cb ch',D.kind.map({x:i for i,x in enumerate(KN)}).fillna(-1).astype(int).values),('points to -16 -8 -1 6 14 22',np.digitize(D.ad,[-16,-8,-1,6,14,22])),('front to 17 23 30 38 46',np.digitize(D.front,[17,23,30,38,46])),('tilt, fifths '+T(D.h.quantile([.2,.4,.6,.8]),'%.0f'),fi('h')),('attack angle, fifths '+T(D.aa.quantile([.2,.4,.6,.8]),'%.0f'),fi('aa')),('pitch at the plate to 74 79 84 88',np.digitize(D.vbp,[74,79,84,88])),('hand left right',D.R.values*1)):
    I=[i for i in np.unique(k) if i>=0]; print('  %-38s'%n,' / '.join('%s (%.1f)'%(T(sh(o0,k==i)),er(o0,k==i)) for i in I),' ; ',' / '.join('%s (%.1f)'%(T(sh(o5,k==i)),er(o5,k==i)) for i in I))
cell=np.digitize(D.z,[2.2,2.7,3.2])*20+np.digitize(D.h,[27,32,37])*5+np.digitize(D.ad,[-4,4,12,20])
def weigh(j): a=np.bincount(cell[j&(D.g==2).values],minlength=90); b=np.bincount(cell[j&(D.g==1).values],minlength=90); return np.where(D.g[j]==2,1.,(a/np.maximum(b,1))[cell[j]])
def wq(v,w,q=Q): i=np.argsort(v); c=(np.cumsum(w[i])-.5*w[i])/w.sum(); return np.interp(q,c,v[i])
W=np.zeros(len(D))
for j in YR: W[j]=weigh(j)
print('### over by 5 against other undercut balls (turn over 30, 5 or more under), weighed to like height, tilt, direction: 5 to 95')
for c in ('aa','bat','front','h','ad','ev','swing_length'):
    ok=D[c].notna().values; q=lambda j,g:wq(D[c].values[j&ok&(D.g==g).values],W[j&ok&(D.g==g).values]); print('  %-12s over %s | others %s | middles by year %s ; %s'%(c,T(q(np.ones(len(D),bool),2)),T(q(np.ones(len(D),bool),1)),T([q(j,2)[3] for j in YR]),T([q(j,1)[3] for j in YR])))
print('  the climb of balls over by 0 against every touched ball, middle: %s ; %s'%(T([D.aa[j&o0].median() for j in YR]),T([D.aa[j].median() for j in YR])),'| on the old line, over by 5: %s'%T([D.aa[j&(D.exold>5).values].median() for j in YR]))
def reg(d,w,cols):
    X=np.column_stack([np.ones(len(d))]+[d[c]-d[c].mean() for c in cols]); sw=np.sqrt(w); y=d.ev.values; b=np.linalg.lstsq(X*sw[:,None],y*sw,rcond=None)[0]; e=(y-X@b)*w; C=np.linalg.inv((X*w[:,None]).T@X); V=C@((X*e[:,None]).T@(X*e[:,None]))@C; return b[1:],np.sqrt(np.diag(V))[1:]
D['u2']=(D.u-55)**2; print('### exit speed for a mph: of the pitch at the plate, of the bat (errors)')
for n,k,w,ct in (('over by 5',(D.g==2).values,W,['ex']),('others, like',(D.g==1).values,W,['ex','u2']),('fair flies 20 to 40',((D.r==3)&D.la.between(20,40)&(D.u<30)).values,np.ones(len(D)),['u','u2'])):
    r=[reg(D[j&k],w[j&k],['vbp','bat']+ct) for j in YR]; print('  %-20s pitch %s (%.2f) | bat %s (%.2f)'%(n,T([x[0][0] for x in r],'%+.2f'),max(np.mean([x[1][0] for x in r])/3**.5,se3([x[0][0] for x in r])),T([x[0][1] for x in r],'%+.2f'),max(np.mean([x[1][1] for x in r])/3**.5,se3([x[0][1] for x in r]))))
print('### launch\'s upper end by tilt (six parts: to 24 28 32 36 40), and its fall for a degree of tilt; part 6: fouls, fair'); f=np.digitize(D.h,[24,28,32,36,40]); QQ=(.9,.95,.975,.99,.997)
def tail(j): A=np.array([D.h[j&(f==i)].mean() for i in range(6)]); L=np.array([D.la[j&(f==i)].quantile(QQ).values for i in range(6)]); C=np.array([D.ceil[j&(f==i)].mean() for i in range(6)]); return A,L,C,-np.polyfit(A,L,1)[0]
for n,g in (('all',np.ones(len(D),bool)),('fouls',F),('fair',~F)):
    A,L,C,_=tail(g); S=np.array([tail(g&j)[3] for j in YR]); print('  %-6s tilt %s, ceiling %s | launch at 90 95 97.5 99 99.7: %s'%(n,T(A,'%.0f'),T(C),' / '.join(T(x,'%.0f') for x in L)),'| 99th less the ceiling',T(L[:,3]-C,'%+.1f')); print('         falls: '+' ; '.join('%g: %s (%.2f)'%(100*q,T(S[:,i],'%.2f'),se3(S[:,i])) for i,q in enumerate(QQ)),'| the ceiling itself falls %.2f'%-np.polyfit(A,C,1)[0])
und=(D.u>30).values
for n,g in (('undercut past 30',und),('  its fouls',und&F),('  its fair',und&~F)): S=np.array([tail(g&j)[3] for j in YR]); A,L,C,_=tail(g); print('  %-18s 99th less the ceiling %s | falls at 90 95 97.5 99: %s (%s)'%(n,T(L[:,3]-C,'%+.1f'),T(S[:,:4].mean(0),'%.2f'),T([se3(S[:,i]) for i in range(4)],'%.2f')))
b=D[(D.r==3)&(D.la>85)]; print('part 6, a ball going backward: launch written past 90: %d of %d; highest %s; fair balls\' files carry a place, fouls\' hc_x written %.2f of 100'%((D.la>90).sum(),len(D),D.la.max(),100*D.hc_x[F].notna().mean()),'| fouls at 85 to 90: %.2f of 100, 80 to 85: %.2f, 75 to 80: %.2f'%tuple(100*D.la[F].between(a,a+4.99).mean() for a in (85,80,75)))
