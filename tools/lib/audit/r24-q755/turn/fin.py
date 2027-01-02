import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v755/turn')
from lib import *
m,o=load('mlb'),load('ours'); M,U=prep(own(m)),prep(own(o))
z6=np.percentile(M.z.values,[100/6*i for i in range(1,6)]); x3=np.percentile(M.ins.values,[100/3,200/3]); print('height sixths cut at',' '.join('%.2f'%v for v in z6),'| side thirds at',' '.join('%+.2f'%v for v in x3))
for q in (M,U):
    q['zz']=np.digitize(q.z.values,z6); q['xx']=np.digitize(q.ins.values,x3); q['z3']=q.zz.values//2
    q['A']=q.c.values; q['B']=q.c.values*6+q.zz.values; q['C']=(q.c.values*6+q.zz.values)*3+q.xx.values
def std(q,mix,key,lo=2,hi=6,least=5,sel=None):
    # the packet's way with wider cells: each step's read balls put at MLB's mix of the cells (all touched balls of `mix`), cells under `least` read balls at either step dropped at both
    r=q[np.isfinite(q.u.values)]; 
    if sel is not None: r=r[sel(r)]; mix=mix[sel(mix)]
    W=mix.groupby(key).size()/len(mix); out={}
    g=r[np.isin(r.s.values,(lo,hi))].groupby([key,'s']).agg(n=('u','size'),mean=('u','mean'),var=('u','var'),hi30=('u',lambda v:100*(v>30).mean()),lo30=('u',lambda v:100*(v<-30).mean())).reset_index()
    a=g[g.s==lo].set_index(key); b=g[g.s==hi].set_index(key); ok=a.index.intersection(b.index); ok=[k for k in ok if a.n[k]>=least and b.n[k]>=least]
    w=W.reindex(ok).values; cov=w.sum(); w=w/w.sum()
    for nm,t in (('lo',a.loc[ok]),('hi',b.loc[ok])):
        mu=(w*t['mean'].values).sum(); within=(w*t['var'].values).sum(); betw=(w*(t['mean'].values-mu)**2).sum()-(w*t['var'].values/t.n.values).sum(); tot=(w*(t['var'].values*(t.n.values-1)/t.n.values+(t['mean'].values-mu)**2)).sum()
        out[nm]=dict(mu=mu,within=within,betw=max(betw,0),tot=tot,hi30=(w*t.hi30.values).sum(),lo30=(w*t.lo30.values).sum(),n=int(t.n.sum()))
    return cov,len(ok),out
def show(tag,v):
    cov,nc,o_=v; a,b=o_['lo'],o_['hi']
    print('  %-46s covered %5.1f cells %4d n %6d %6d | total SD %.1f>%.1f ratio %.3f | inside cells %.1f>%.1f ratio %.3f | between cells\' means %.1f>%.1f | mean %.1f>%.1f (%+.1f) | over+30 %.1f>%.1f under-30 %.1f>%.1f'%(
      tag,100*cov,nc,a['n'],b['n'],np.sqrt(a['tot']),np.sqrt(b['tot']),np.sqrt(b['tot']/a['tot']),np.sqrt(a['within']),np.sqrt(b['within']),np.sqrt(b['within']/a['within']),np.sqrt(a['betw']),np.sqrt(b['betw']),a['mu'],b['mu'],b['mu']-a['mu'],a['hi30'],b['hi30'],a['lo30'],b['lo30']))
print('=== 9. the packet\'s way (MLB\'s mix of cells), cells widened; -4 against +4')
NMS=(('A','kind x 3in depth x strikes'),('B','+ height sixths'),('C','+ height sixths x side thirds'))
for n,q in (('MLB',M),('ours',U)):
    for k,t in NMS: show(n+' '+t,std(q,M,k))
    for z3,t in enumerate(('low third','mid third','high third')): show(n+' C, '+t,std(q,M,'C',sel=lambda r,z3=z3:r.z3.values==z3))
    for k_,t in enumerate(('fastballs','breaking','off-speed')): show(n+' C, '+t,std(q,M,'C',sel=lambda r,k_=k_:r.kind.values==k_))
    for lo,hi in ((-99,18),(18,24),(24,30),(30,36),(36,42),(42,999)): show(n+' C, depth %d to %d'%(lo,hi),std(q,M,'C',sel=lambda r,lo=lo,hi=hi:(r.dep.values>=lo)&(r.dep.values<hi)))
    for t,f in (('in zone',lambda r:(r.zone.values>=1)&(r.zone.values<=9) if 'zone' in r else (np.abs(r.ins.values)<=.83)&(r.z.values>=1.5)&(r.z.values<=3.5)),('under two strikes',lambda r:r.st.values<2),('two strikes',lambda r:r.st.values>=2),('60 mph up',lambda r:r.bs.values>=60)): show(n+' C, '+t,std(q,M,'C',sel=f))
    if n=='MLB':
        for y in (2024,2025,2026): show(n+' C, %d'%y,std(q[q.y.values==y],M,'C'))
    for lo,hi,t in ((3,5,'-2 against +2'),(1,7,'-6 against +6'),(0,8,'-8 against +8')): show(n+' C, '+t,std(q,M,'C',lo=lo,hi=hi))
print('\n=== 10. A with the pitch held the packet\'s way (of 100 touched; cells with 5 or more touched at both steps)')
def stdA(q,mix,key,lo=2,hi=6,least=5):
    W=mix.groupby(key).size()/len(mix); q=q.assign(fair=100.*(q.res.values==2),f25=100.*((q.res.values==1)&(q.la.values>=25)),f50=100.*((q.res.values==1)&(q.la.values>=50)),flo=100.*((q.res.values==1)&(q.la.values<25)),fun=100.*((q.res.values==1)&np.isnan(q.la.values)),hz=100.*(q.z.values>=2.68))
    g=q[np.isin(q.s.values,(lo,hi))].groupby([key,'s'])[['fair','f25','f50','flo','fun','hz']].agg(['mean','size']); g.columns=['_'.join(c) for c in g.columns]; g=g.reset_index()
    a=g[g.s==lo].set_index(key); b=g[g.s==hi].set_index(key); ok=a.index.intersection(b.index); ok=[k for k in ok if a.fair_size[k]>=least and b.fair_size[k]>=least]; w=W.reindex(ok).values; cov=w.sum(); w=w/w.sum()
    return cov,{c:((w*a.loc[ok,c+'_mean'].values).sum(),(w*b.loc[ok,c+'_mean'].values).sum()) for c in ('fair','f25','f50','flo','fun','hz')}
for n,q in (('MLB',M),('ours',U)):
    for k,t in NMS:
        cov,r=stdA(q,M,k); print('  %s %-32s covered %5.1f | fair %.1f>%.1f | foul 25 up %.1f>%.1f | foul 50 up %.1f>%.1f | foul under 25 %.1f>%.1f | unread %.1f>%.1f | pitches in the high third %.1f>%.1f'%((n,t,100*cov)+r['fair']+r['f25']+r['f50']+r['flo']+r['fun']+r['hz']))
print('\n=== 11. unread fouls, the hardest bound: every unread foul at +4 put at +90 or -90 by turns, at -4 at the mean (and the other way round)')
w=wts(M,M)[0]
def hard(q,w,ext_step,mean_step):
    res={}
    for j,how in ((ext_step,'ext'),(mean_step,'mean')):
        k=(q.s.values==j)&(w>0); u=q.u.values[k].copy(); z=w[k]/w[k].sum(); un=np.isnan(u)&(q.res.values[k]==1); rd=np.isfinite(u); mu=(u[rd]*z[rd]).sum()/z[rd].sum()
        u[un]=np.where(np.arange(un.sum())%2==0,90.,-90.) if how=='ext' else mu
        ok=np.isfinite(u); zz=z[ok]/z[ok].sum(); mm=(u[ok]*zz).sum(); res[j]=np.sqrt((zz*(u[ok]-mm)**2).sum())
    return res
r=hard(M,w,6,2); print('  extreme at +4, mean at -4: SD %.1f > %.1f ratio %.3f'%(r[2],r[6],r[6]/r[2])); r=hard(M,w,2,6); print('  extreme at -4, mean at +4: SD %.1f > %.1f ratio %.3f'%(r[2],r[6],r[6]/r[2]))
