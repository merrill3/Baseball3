import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v752/turn'); from steps import *
m=mlb(); o=ours(); M=prep(m); ED=np.arange(12,49,3)
x=M[(M.kind==0)&M.sl.notna()].copy(); t=x[(x.res>0)&x.dep.notna()].copy()
g=t.groupby('unit'); x['slm']=x.unit.map(g.sl.mean()); x['dpm']=x.unit.map(g.dep.mean()); x=x[x.slm.notna()]; t=x[(x.res>0)&x.dep.notna()]
A=lambda q:np.column_stack([np.ones(len(q)),q.sl-q.slm,(q.sl-q.slm)**2,q.ins,q.z,q.mph-94])
b=np.linalg.lstsq(A(t),(t.dep-t.dpm).values,rcond=None)[0]; pr=A(t)@b; r2=1-((t.dep-t.dpm-pr)**2).sum()/((t.dep-t.dpm)**2).sum(); print('MLB touched fastballs: depth from swing length (own means, side, height, speed): R2 %.3f, resid SD %.2f in; coef inches per ft of swing length %.2f'%(r2,(t.dep-t.dpm-pr).std(),b[1]))
x['pd']=x.dpm+A(x)@b; s=np.digitize(x.pd.values,ED)-1; st=np.digitize(t.dep.values,ED)-1; tt=(x.res>0).values
f=lambda v,ss,i: fmt([v[i&(ss==j)].mean() if (i&(ss==j)).sum()>=30 else np.nan for j in range(12)],'%+5.2f')
al=np.ones(len(x),bool)
print('by MEASURED depth, touched        ',fmt([t.d.values[st==j].mean() for j in range(12)],'%+5.2f'))
print('by PREDICTED depth, touched       ',f(x.d.values,s,tt))
print('by PREDICTED depth, all swings    ',f(x.d.values,s,al))
print('by PREDICTED depth, the misses    ',f(x.d.values,s,~tt))
print('miss share by predicted depth     ',fmt([100*(~tt)[s==j].mean() if (s==j).sum()>=30 else np.nan for j in range(12)]))
print('n by predicted depth (thousands)  ',fmt([(s==j).sum()/1000 for j in range(12)],'%5.1f'))
def fall(i,a=7,b=11): v=x.d.values; return v[i&(s==b)].mean()-v[i&(s==a)].mean()
def bootfall(sel):
    fz,_=pd.factorize(x.who); nb=fz.max()+1; v=x.d.values; S=np.zeros((nb,4))
    for j,bn in enumerate((7,11)): i=sel&(s==bn); S[:,2*j]=np.bincount(fz[i],v[i],nb); S[:,2*j+1]=np.bincount(fz[i],minlength=nb)
    r=np.random.default_rng(4); Wt=r.multinomial(nb,np.ones(nb)/nb,size=300).astype(float); T=Wt@S; return (T[:,2]/T[:,3]-T[:,0]/T[:,1]).std()
print('45-48 less 33-36 by predicted depth: touched %+.2f (%.2f) | misses in %+.2f (%.2f) | misses alone %+.2f (%.2f)'%(fall(tt),bootfall(tt),fall(al),bootfall(al),fall(~tt),bootfall(~tt)))
print('   39-42 less 33-36: touched %+.2f | misses in %+.2f'%(fall(tt,7,9),fall(al,7,9)))
# untracked fair balls: are they different?
fr=m[m.res==2]; print('\nMLB fair balls: exit speed tracked bat %.1f (sd %.1f) untracked %.1f (sd %.1f); launch: %.1f vs %.1f ; share EV missing tracked %.1f untracked %.1f'%(fr.ev[fr.bs.notna()].mean(),fr.ev[fr.bs.notna()].std(),fr.ev[fr.bs.isna()].mean(),fr.ev[fr.bs.isna()].std(),fr.la[fr.bs.notna()].mean(),fr.la[fr.bs.isna()].mean(),100*fr.ev[fr.bs.notna()].isna().mean(),100*fr.ev[fr.bs.isna()].isna().mean()))
ms=m[m.res==0]; print('MLB misses untracked vs tracked: low-third share %.1f vs %.1f ; two-strike share %.1f vs %.1f; breaking share %.1f vs %.1f'%(100*(ms.z[ms.bs.isna()]<2.04).mean(),100*(ms.z[ms.bs.notna()]<2.04).mean(),100*(ms.st[ms.bs.isna()]==2).mean(),100*(ms.st[ms.bs.notna()]==2).mean(),100*(ms.kind[ms.bs.isna()]==1).mean(),100*(ms.kind[ms.bs.notna()]==1).mean()))
# full-swing only shares: MLB tracked >=50 vs ours >=50, and kept-in-steps
for n,q in (('MLB tracked 50+',m[m.bs>=50]),('MLB in steps',M),('ours 50+',o[o.bs>=50]),('ours in steps',prep(o))): print('%-16s miss/foul/fair'%n,fmt(100*np.bincount(q.res,minlength=3)/len(q)))
for k,kn in enumerate(('fast','break','off')): print('   %s: MLB all %.1f | MLB 50+ %.1f | ours all %.1f'%(kn,100*(m.res[m.kind==k]==0).mean(),100*(m.res[(m.kind==k)&(m.bs>=50)]==0).mean(),100*(o.res[o.kind==k]==0).mean()))
