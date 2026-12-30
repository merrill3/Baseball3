# 7b2f25 (694), part 2: the seconds, and the slope by the batter, in the late cells.   python3 -I -W ignore part2.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib25 import *
m,n=men(); o=legs(); a4=o[o.man.between(3,6)&(o.t>0)].reset_index(drop=True); q=blur(a4); nm=dict(N4)
late=(lambda g:set(g.index[g['median']>=2.09]))(q.groupby(cell(q)).t.agg(['median','size']))
m['c'],q['c']=cell(m),cell(q); m=m[m.c.isin(late)].reset_index(drop=True); q=q[q.c.isin(late)].reset_index(drop=True); SD=.07
def chance(o,d):   # hit chance with the ball at first d s sooner; a ball with no play tried at first stays what it was
    mv=(o.race==1)&(o.base==1)&(o.hit|(o.code==1)); fl=np.where(o.carry==1,-9,o['cov']); t1=np.maximum(o.t1-d,np.minimum(fl,o.t1)); p=1/(1+np.exp(np.clip((o.tb-t1)/SD,-50,50))); return np.where(mv,p,o.hit*1.)
print('check, d 0: chance, played, by man',{nm[p]:'%.1f %.1f'%(100*chance(q[q.man==p],0).mean(),100*q[q.man==p].hit.mean()) for p in nm},'| no race at first tried, of 100 late balls',{nm[p]:'%.1f'%(100*((q.race==0)[q.man==p]).mean()) for p in nm},'of 100 of our late hits',{nm[p]:'%.0f'%(100*((q.race==0)[(q.man==p)&q.hit]).mean()) for p in nm})
D=np.arange(-.3,1.51,.02)
def seconds(m,q,least=20):   # d where ours, on MLB's balls cell by cell, gives MLB's hits
    A=m.groupby('c').hit.agg(['mean','size']); s=q.groupby('c').size(); k=[c for c in A.index if A['size'][c]>=least and s.get(c,0)>=least]
    if not k: return None
    N=A['size'][k].values; T=N.sum(); u=q[q.c.isin(k)]; f=np.array([(pd.Series(chance(u,d)).groupby(u.c.values).mean()[k].values*N).sum()/T for d in D]); inv=lambda t: np.interp(-t,-f,D) if t>f[-1] else np.nan
    M=(A['mean'][k].values*N).sum()/T; yr=[np.nansum(m[m.y==y].groupby('c').hit.mean().reindex(k).fillna(A['mean'][k]).values*N)/T for y in Y]; se=max(np.std(yr,ddof=1)/np.sqrt(3),np.sqrt((A['mean'][k]*(1-A['mean'][k])*N).sum())/T); sl=(inv(M-se)-inv(M+se))/2
    return M,f[np.argmin(abs(D))],inv(M),[inv(v) for v in yr],sl,T,f[-1]
def line(t,m,q):
    r=seconds(m,q); print('  %-22s'%t+('thin' if r is None else 'MLB %.1f ours %.1f of 100 | d %.2f s (years %s; error %.2f) | MLB balls %d; floor with any d %.1f'%(100*r[0],100*r[1],r[2],' '.join('%.2f'%v for v in r[3]),r[4],r[5],100*r[6])))
for t,f in (('all bases',lambda d:d.man>0),('bases empty',lambda d:d.bases==0)):
    print(t); 
    for p in nm: line(nm[p],m[f(m)&(m.man==p)],q[f(q)&(q.man==p)])
print('by exit speed'); 
for p in (4,5,6):
    for j,l in enumerate(('under 60','60','70','80 up')): g=lambda d:d[(d.man==p)&(np.minimum(np.digitize(d.ev,EV),3)==j)]; line(nm[p]+' '+l,g(m),g(q))
print('by feet from home')
for p in (4,5,6):
    for j,l in enumerate(('under 75','75','90','105','120','135 up')): g=lambda d:d[(d.man==p)&(np.digitize(d.r,FT)==j)]; line(nm[p]+' '+l,g(m),g(q))
E3=np.nanpercentile(m.h2f,[33.3,66.7]); print('\nslope: hits of 100 by fast, middle, slow (cut %.2f %.2f), and the third\'s own middle seconds; MLB (error of fast less slow) | ours'%tuple(E3))
for p in nm:
    r=[]
    for d in (m,q):
        d=d[(d.man==p)&d.h2f.notna()]; g=[d[(d.h2f>=a)&(d.h2f<b)] for a,b in ((0,E3[0]),(E3[0],E3[1]),(E3[1],99))]; e=100*np.sqrt(sum(x.hit.var()/len(x) for x in (g[0],g[2]))); r.append('%s, less %.1f (%.1f), per .1 s %.1f; seconds %s'%(' '.join('%.1f'%(100*x.hit.mean()) for x in g),100*(g[0].hit.mean()-g[2].hit.mean()),e,10*(g[0].hit.mean()-g[2].hit.mean())/(g[2].h2f.median()-g[0].h2f.median()),' '.join('%.2f'%x.h2f.median() for x in g)))
    print('  %-7s'%nm[p]+' | '.join(r))
