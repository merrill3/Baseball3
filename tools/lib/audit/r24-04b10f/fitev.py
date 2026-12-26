# The small exit-speed refit: league numbers alone, on H1's balls in play of one season (recev.js, paired dice), to MLB's exit-speed curve by group, with 95+ by the bat's direction beside it.   fitev.py REC IN.json OUT.json FREE   FREE: letters of l (along.lose) t (hit.top) o (hit.off) h (hand.size) v (edge.over) e (along.end.0)
from paper import *; from scipy.optimize import least_squares
rec,inp,out,free=sys.argv[1:]; a=np.fromfile(rec,np.float32).reshape(-1,15).astype(float); a=a[(abs(a[:,6])<=45)&np.isfinite(a).all(1)]; O=pd.DataFrame(a[:,:9],columns='t in_ z v tm la pull id ev'.split()); O['t']=O.t.astype(int); O['g']=GR[O.t]; DV=a[:,9:]-a[:,8:9]; O['ad']=ours.point(O,O.tm.values)
KEY='SWING.along.lose SWING.hit.top SWING.hit.off SWING.along.hand.size SWING.hit.edge.over SWING.along.end.0'.split(); ST=[.1,-.02,.05,.05,.02,-1.]; NOW=[.3472,1.035,.4979,.1589,.0682,47.9002]; ix=['ltohve'.index(c) for c in free]
M=load('/root/b3-audit/ruled'); M=M[M.X&M.ev.notna()]; TR=pd.read_pickle('/root/w/mlbsw.pkl'); TR=TR[TR.X&TR.ev.notna()]; e=np.array([0,50,60,65,70,75,80,85,90,95,100,105,110,130.]); D_=[-91,-30,-20,-10,0,10,20,30,91]
soft=lambda ev,x:ndtr((ev[:,None]-x[None,:])/1.0); cdf=lambda ev:soft(ev,e[1:-1]).mean(0); mc=[cdf(M.ev.values[M.g==g]) for g in range(3)]; od=O.g.values*8+np.clip(np.digitize(O.ad,D_)-1,0,7); td=TR.g.values*8+np.clip(np.digitize(TR.ad,D_)-1,0,7); mm=np.bincount(td,TR.ev,24)/np.bincount(td,minlength=24); nd=np.bincount(od,minlength=24); wd=np.sqrt(nd/len(O)); G=[O.g.values==g for g in range(3)]; mla=[ (M.la.between(8,50)&(M.ev>=95)).mean()]
def ev(x): return O.ev.values+sum(DV[:,i]*v for i,v in zip(ix,x))
def res(x): y=ev(x); return np.concatenate([*[100*(cdf(y[G[g]])-mc[g])*(1.3,1,.6)[g] for g in range(3)],4*wd*(np.bincount(od,y,24)/np.maximum(nd,1)-mm),np.array(x)*.15])
r=least_squares(res,np.zeros(len(ix)),diff_step=.05,x_scale=1.,max_nfev=15); x=r.x
q=[1,5,10,20,30,40,50,60,70,80,90,95,99]; h=np.arange(40,121,4); H=lambda v:np.histogram(np.clip(v,40.001,119.9),h)[0]/len(v)
for n,y in (('MLB',M.ev.values),('before',O.ev.values),('after',ev(x))):
    print(n.ljust(6),'exit speed at 1 5 10 20 .. 90 95 99 %',' '.join('%.1f'%v for v in np.percentile(y,q)),'| mean %.2f 95+ %.2f 105+ %.2f'%(y.mean(),100*(y>=95).mean(),100*(y>=105).mean()),'| wrong place %.2f'%(50*abs(H(y)-H(M.ev.values)).sum()),'| 95+ by group',' '.join('%.1f'%(100*(y[(M if n=='MLB' else O).g.values==g]>=95).mean()) for g in range(3)))
print('mean mph by direction, MLB/before/after'); y=ev(x)
for g in range(3): print('  ',GN[g],' '.join('%.0f/%.0f/%.0f'%(mm[k],O.ev.values[od==k].mean(),y[od==k].mean()) if nd[k]>20 else '.' for k in range(g*8,g*8+8)))
new={KEY[i]:round(NOW[i]+ST[i]*v,4) for i,v in zip(ix,x)}; print(free,'cost %.1f, was %.1f'%(r.cost,(res(np.zeros(len(ix)))**2).sum()/2),new)
Z=json.load(open(inp)); [Z.__setitem__(k,v) for k,v in new.items() if k!='SWING.along.end.0']
if 'SWING.along.end.0' in new: Z['SWING.along.end']=[new['SWING.along.end.0'],2.9868]
json.dump(Z,open(out,'w'))
