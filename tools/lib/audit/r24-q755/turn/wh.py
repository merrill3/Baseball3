import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v755/turn')
from lib import *
m,o=load('mlb'),load('ours'); M,U=prep(own(m)),prep(own(o))
def per(q,key,lo,hi,least=20,minread=300):
    r=q[np.isfinite(q.u.values)]; n=r.groupby(key).u.transform('size').values; r=r[n>=minread]
    a=r[lo(r)].groupby(key).u.agg(['size','std','mean','median']); b=r[hi(r)].groupby(key).u.agg(['size','std','mean','median'])
    j=a.join(b,lsuffix='a',rsuffix='b',how='inner'); j=j[(j.sizea>=least)&(j.sizeb>=least)]
    rt=(j.stdb/j.stda).values; dm=(j.meanb-j.meana).values; dmd=(j.medianb-j.mediana).values
    return r[key].nunique(),len(j),np.median(rt),np.percentile(rt,25),np.percentile(rt,75),100*(rt<1).mean(),np.median(dm),np.median(dmd),100*(dm<0).mean(),np.median(j.sizea),np.median(j.sizeb)
print('=== 5. within hitters (300 or more read balls); each hitter\'s own SD at fast over own SD at slow; across hitters')
for n,q in (('MLB',M),('ours',U)):
    for key in ('unit','bat'):
        for t,lo,hi in (('step -4 vs +4',lambda r:r.s.values==2,lambda r:r.s.values==6),('d<=-3 vs d>=+3',lambda r:r.d.values<=-3,lambda r:r.d.values>=3)):
            v=per(q,key,lo,hi); print('  %s by %s, %-16s hitters %d used %d | ratio median %.3f (quartiles %.3f, %.3f), under 1: %.0f of 100 | mean shift median %+.1f, median shift %+.1f, mean falls in %.0f of 100 | median n slow %d fast %d'%((n,key,t)+v))
def pooled(q,keys,col='u',lo=2,hi=6,least=3,boot=100,hitters=None):
    # variance of col about the cell's own mean at each step; cells weighted the same (min of the two counts) at both steps; error: resampling hitters
    r=q[np.isfinite(q[col].values)&np.isin(q.s.values,(lo,hi))]
    if hitters is not None: r=r[np.isin(r.unit.values,hitters)]
    cid=pd.factorize(pd.MultiIndex.from_frame(r[keys]))[0]; r=r.assign(cid=cid)
    g=r.groupby(['cid','s'])[col].agg(['size','var','mean']).reset_index()
    a=g[g.s==lo].drop(columns='s'); b=g[g.s==hi].drop(columns='s'); j=a.merge(b,on='cid',suffixes=('a','b')); j=j[(j.sizea>=least)&(j.sizeb>=least)]
    w=np.minimum(j.sizea,j.sizeb).values.astype(float); va,vb,ma,mb=j.vara.values,j.varb.values,j.meana.values,j.meanb.values
    f=lambda ww:(np.sqrt((ww*vb).sum()/(ww*va).sum()),np.sqrt((ww*va).sum()/ww.sum()),np.sqrt((ww*vb).sum()/ww.sum()),(ww*(mb-ma)).sum()/ww.sum(),(ww*ma).sum()/ww.sum())
    e=f(w); B=[]
    if boot>1 and 'unit' in keys:
        h=pd.factorize(r.drop_duplicates('cid').set_index('cid').unit.reindex(j.cid).values)[0]; nh=h.max()+1; rng=np.random.default_rng(3)
        for _ in range(boot): c=np.bincount(rng.integers(0,nh,nh),minlength=nh)[h]; B.append(f(w*c))
    B=np.array(B) if B else np.full((2,5),np.nan)
    return dict(cells=len(j),w=int(w.sum()),ratio=e[0],rse=B[:,0].std(),sda=e[1],sdb=e[2],shift=e[3],sse=B[:,3].std(),ma=e[4])
def pr(tag,v): print('  %-58s cells %5d weight %6d | ratio %.3f (%.3f) | SD %.1f > %.1f | mean %.1f, shift %+.2f (%.2f)'%(tag,v['cells'],v['w'],v['ratio'],v['rse'],v['sda'],v['sdb'],v['ma'],v['shift'],v['sse']))
for q in (M,U):
    q['d6']=np.digitize(q.dep.values,[24,30,36]); q['s2']=(q.st.values>=2); q['zb']=np.clip(np.floor(q.z.values/.25),2,17).astype(int); q['xb']=np.clip(np.floor(q.ins.values/.25),-6,6).astype(int); q['z3']=np.digitize(q.z.values,[2.14,2.68]); q['one']=0
    q['hi30']=np.where(np.isfinite(q.u.values),100.*(q.u.values>30),np.nan); q['lo30']=np.where(np.isfinite(q.u.values),100.*(q.u.values<-30),np.nan)
    q['fair']=100.*(q.res.values==2); q['f25']=100.*((q.res.values==1)&(q.la.values>=25)); q['f50']=100.*((q.res.values==1)&(q.la.values>=50)); q['flow']=100.*((q.res.values==1)&(q.la.values<25)); q['fun']=100.*((q.res.values==1)&np.isnan(q.la.values))
print('\n  pooled inside cells, -4 against +4 (variance about each cell\'s own mean at each step)')
for n,q in (('MLB',M),('ours',U)):
    nr=q[np.isfinite(q.u.values)].groupby('unit').u.size(); H=nr.index[nr>=300].values; print('  --',n,'hitters with 300 or more read balls:',len(H))
    for t,keys in (('hitter',['unit']),('hitter x 4 depth bands x strikes',['unit','d6','s2']),('hitter x 4 depth x strikes x kind',['unit','d6','s2','kind']),('hitter x 4 depth x strikes x kind x height third',['unit','d6','s2','kind','z3'])):
        pr(n+' '+t,pooled(q,keys,hitters=H))
    for t,lo,hi in (('-2 against +2',3,5),('-6 against +6',1,7)): pr(n+' hitter x 4 depth x strikes, '+t,pooled(q,['unit','d6','s2'],lo=lo,hi=hi,hitters=H))
print('\n=== 7. the pitch held too: pooled inside cells without hitters, -4 against +4')
for n,q in (('MLB',M),('ours',U)):
    for t,keys in (('kind x 3-inch depth x strikes (the packet\'s cells)',['c']),('+ height in quarter feet',['c','zb']),('+ height and side in quarter feet',['c','zb','xb']),('+ height, side, balls',['c','zb','xb','balls'])):
        v=pooled(q,keys,boot=1); pr(n+' turn, '+t,v)
    for col in ('la','aa'): pr(n+' %s alone, + height and side'%col,pooled(q[np.isfinite(q.u.values)],['c','zb','xb'],col=col,boot=1))
    for z3,t in enumerate(('low third','mid third','high third')): pr(n+' turn, + height and side, '+t,pooled(q[q.z3.values==z3],['c','zb','xb'],boot=1))
    for k,t in enumerate(('fastballs','breaking','off-speed')): pr(n+' turn, + height and side, '+t,pooled(q[q.kind.values==k],['c','zb','xb'],boot=1))
    for d6,t in enumerate(('depth under 24','24 to 30','30 to 36','36 up')): pr(n+' turn, + height and side, '+t,pooled(q[q.d6.values==d6],['c','zb','xb'],boot=1))
    if n=='MLB':
        for y in (2024,2025,2026): pr(n+' turn, + height and side, %d'%y,pooled(q[q.y.values==y],['c','zb','xb'],boot=1))
    print('   %s shares of 100, -4 then the change to +4, inside cells:'%n)
    for t,keys in (('packet\'s cells',['c']),('+ height and side',['c','zb','xb'])):
        o_=[]
        for col,nm in (('hi30','turn over +30 (of read)'),('lo30','turn under -30 (of read)'),('fair','fair'),('f25','foul 25 up'),('f50','foul 50 up'),('flow','foul under 25'),('fun','foul unread')):
            v=pooled(q,keys,col=col,boot=1); o_.append('%s %.1f %+.1f'%(nm,v['ma'],v['shift']))
        print('     %-18s'%t,' | '.join(o_))
print('\n=== 8. slopes a mph of d, |d|<=6, inside cells: fair share, fouls 25 up; and the turn on pitch height (degrees a foot) at each step')
for n,q0 in (('MLB',m),('ours',o)):
    q=prep(own(q0,lim=10)); i=np.abs(q.d.values)<=6; q=q[i].reset_index(drop=True); x=q.d.values
    zb=np.clip(np.floor(q.z.values/.25),0,20); xb=np.clip(np.floor(q.ins.values/.25),-8,8); vcl=np.where(q.kind.values==0,np.digitize(q.mph.values,[93,96]),3+np.digitize(q.mph.values,[80,86]))
    g=vcl*1e6+xb*1e4+zb*1e2+q.balls.values*10+q.st.values; gd=g*14+dstep(q.dep.values); c=q.c.values
    for nm,y in (('fair',100.*(q.res.values==2)),('foul 25 up',100.*((q.res.values==1)&(q.la.values>=25))),('foul 50 up',100.*((q.res.values==1)&(q.la.values>=50)))):
        print('  %s %-11s raw %+.2f | same depth %+.2f | same depth + height, side (quarter feet) %+.2f | same pitch (speed class, place, count) and depth %+.2f'%(n,nm,fe_slope(x,y,c*0),fe_slope(x,y,c),fe_slope(x,y,c*1e4+zb*100+xb+8),fe_slope(x,y,gd)))
for n,q in (('MLB',M),('ours',U)):
    r=q[np.isfinite(q.u.values)]; print('  %s turn on height, degrees a foot, inside the packet\'s cells, by step:'%n,' '.join('%5.1f'%fe_slope(r.z.values[r.s.values==j],r.u.values[r.s.values==j],r.c.values[r.s.values==j]) for j in range(9)))
    print('  %s launch on height:'%n,' '.join('%5.1f'%fe_slope(r.z.values[r.s.values==j],r.la.values[r.s.values==j],r.c.values[r.s.values==j]) for j in range(9)),'| climb on height:',' '.join('%5.1f'%fe_slope(r.z.values[r.s.values==j],r.aa.values[r.s.values==j],r.c.values[r.s.values==j]) for j in range(9)))
    w=wts(q,M)[0]; print('  %s mean height of the pitch by step, ft (standardized): '%n,' '.join('%.2f'%(share(q,w,q.z.values)[j]/100) for j in range(9)),'| side (inside +):',' '.join('%+.2f'%(share(q,w,q.ins.values)[j]/100) for j in range(9)))
print('\n=== 6. accounting: the turn at -4 and +4 (standardized), shares over +30 and under -30 of 100 read balls; then what a shift alone and a wider spread alone would make of +4')
for n,q in (('MLB',M),('ours',U)):
    w=wts(q,M)[0]; t=tstats(q,w); a,b=t[2],t[6]
    print('  %s actual -4: over+30 %.1f under-30 %.1f middle %.1f | +4: over %.1f under %.1f middle %.1f'%(n,a['hi'],a['lo'],100-a['hi']-a['lo'],b['hi'],b['lo'],100-b['hi']-b['lo']))
    k=(q.s.values==6)&np.isfinite(q.u.values)&(w>0); u=q.u.values[k]; z=w[k]/w[k].sum(); aa=q.aa.values[k]; la=q.la.values[k]; fo=(q.res.values[k]==1)
    k2=(q.s.values==2)&np.isfinite(q.u.values)&(w>0); z2=w[k2]/w[k2].sum(); la2=q.la.values[k2]; u2=q.u.values[k2]
    dm=a['mean']-b['mean']; dmed=a['p'][2]-b['p'][2]; sc=a['sd']/b['sd']
    C=[('+4 as is',u),('shift by the mean (%+.1f)'%dm,u+dm),('shift by the median (%+.1f)'%dmed,u+dmed),('spread x %.3f about the mean, no shift'%sc,b['mean']+(u-b['mean'])*sc),('both (mean shift)',a['mean']+(u-b['mean'])*sc)]
    for t_,x in C: print('     %-44s over+30 %.1f under-30 %.1f | launch 25 up (climb kept) %.1f, launch under -20 %.1f'%(t_,100*z[x>30].sum(),100*z[x<-30].sum(),100*z[(x+aa)>=25].sum(),100*z[(x+aa)<-20].sum()))
    print('     %-44s over+30 %.1f under-30 %.1f | launch 25 up %.1f, launch under -20 %.1f'%('-4 as is',100*z2[u2>30].sum(),100*z2[u2<-30].sum(),100*z2[la2>=25].sum(),100*z2[la2<-20].sum()))
    fo2=(q.res.values[k2]==1)
    print('     of read balls at -4: fouls 25 up %.1f, of which turn over +30: %.0f of 100; at +4: %.1f, %.0f of 100'%(100*z2[fo2&(la2>=25)].sum(),100*z2[fo2&(la2>=25)&(u2>30)].sum()/z2[fo2&(la2>=25)].sum(),100*z[fo&(la>=25)].sum(),100*z[fo&(la>=25)&(u>30)].sum()/z[fo&(la>=25)].sum()))
    print('     skew check, turn quantiles 5 10 25 50 75 90 95: -4',' '.join('%.0f'%v for v in wquant(u2,z2,[5,10,25,50,75,90,95])),'| +4',' '.join('%.0f'%v for v in wquant(u,z,[5,10,25,50,75,90,95])))
    # spread about the median, each side
    for t_,x,zz in (('-4',u2,z2),('+4',u,z)):
        md=wquant(x,zz,[50])[0]; up=np.sqrt((zz*(x-md)**2)[x>md].sum()/zz[x>md].sum()); dn=np.sqrt((zz*(x-md)**2)[x<md].sum()/zz[x<md].sum()); print('     %s median %.0f, root mean square above it %.1f, below it %.1f'%(t_,md,up,dn))
