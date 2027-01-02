import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v752/turn'); from steps import *
m=mlb(); o=ours(); ED=np.arange(12,49,3)
M,U=prep(m),prep(o); M['two']=M.st>=2; U['two']=U.st>=2
# two-strike share by step
def two(q,isM):
    f,_=pd.factorize(q.who if isM else q.y); nb=f.max()+1; k=q.k.values; i=np.abs(k)<=8; A=np.zeros((nb,17)); Bn=np.zeros((nb,17)); np.add.at(A,(f[i],k[i]+8),q.two.values[i].astype(float)); np.add.at(Bn,(f[i],k[i]+8),1.0); v=100*A.sum(0)/Bn.sum(0)
    if isM: r=np.random.default_rng(5); Wt=r.multinomial(nb,np.ones(nb)/nb,size=200).astype(float); e=(100*(Wt@A)/(Wt@Bn)).std(0)
    else: e=(100*A/Bn).std(0,ddof=1)/2
    return v,e
for n,q,isM in (('MLB',M,True),('ours',U,False)): v,e=two(q,isM); print(n,'two-strike share by step',fmt(v),'| se at -8,0,8',fmt(e[[0,8,16]],'%.1f'),'| whole %.1f'%(100*q.two.mean()))
def gap2(q): g=q.groupby(['unit','two']).d.agg(['mean','size']).unstack().dropna(); w=1/(1/g['size'][False]+1/g['size'][True]); return ((g['mean'][True]-g['mean'][False])*w).sum()/w.sum()
print('same batter, two strikes less under two, mph: MLB %+.2f ours %+.2f'%(gap2(M),gap2(U)))
# touched only, own mean over touched
Mt=prep(m[m.res>0],base='all'); Ut=prep(o[o.res>0],base='all')
def byd(q,col='dep',val='d'):
    s=np.digitize(q[col].values,ED)-1; return s
def fall(q,isM,col='dep',a=7,b=11,val='d'):
    s=byd(q,col); v=q[val].values
    def one(i): return v[i&(s==b)].mean()-v[i&(s==a)].mean()
    al=np.ones(len(q),bool); f0=one(al)
    if isM:
        f,_=pd.factorize(q.who); nb=f.max()+1; S=np.zeros((nb,4)); 
        for j,(bn) in enumerate((a,b)): i=s==bn; S[:,2*j]=np.bincount(f[i],v[i],nb); S[:,2*j+1]=np.bincount(f[i],minlength=nb)
        r=np.random.default_rng(9); Wt=r.multinomial(nb,np.ones(nb)/nb,size=300).astype(float); T=Wt@S; e=(T[:,2]/T[:,3]-T[:,0]/T[:,1]).std()
    else: Y=[one((q.y==y).values) for y in sorted(q.y.unique())]; e=np.std(Y,ddof=1)/2
    return f0,e,int((s==a).sum()),int((s==b).sum())
ZN=lambda q:(q.ins.abs()<=.83)&q.z.between(1.5,3.5)
print('\nTOUCHED, own mean over touched: bat speed 45-48 less 33-36 (se) [n 33-36, n 45-48]')
for nm,f in (('fastballs all',lambda q:q.kind==0),('fastballs zone',lambda q:(q.kind==0)&ZN(q)),('fast <2 strikes',lambda q:(q.kind==0)&(q.st<2)),('fast 2 strikes',lambda q:(q.kind==0)&(q.st>=2)),('fast zone <2',lambda q:(q.kind==0)&ZN(q)&(q.st<2)),('fast zone 2',lambda q:(q.kind==0)&ZN(q)&(q.st>=2)),('slow all',lambda q:q.kind>0)):
    print('  %-16s MLB %+.2f (%.2f) [%d %d] | ours %+.2f (%.2f) [%d %d]'%(nm,*fall(Mt[f(Mt)].reset_index(drop=True),True),*fall(Ut[f(Ut)].reset_index(drop=True),False)))
print('whole line, fastballs, mean d by 3-inch step 12..48:'); 
for n,q in (('MLB',Mt[Mt.kind==0]),('ours',Ut[Ut.kind==0])): s=byd(q); print('  %-5s'%n,fmt([q.d.values[s==j].mean() if (s==j).sum()>=30 else np.nan for j in range(12)],'%+5.2f'),' n share',fmt([100*(s==j).mean() for j in range(12)],'%4.1f'))
# whole distribution in the two bins
print('distribution of d in the two depth steps (touched fastballs): mean sd p10 p50 p90')
for n,q in (('MLB',Mt[Mt.kind==0]),('ours',Ut[Ut.kind==0])):
    s=byd(q)
    for j,l in ((7,'33-36'),(11,'45-48')): x=q.d.values[s==j]; print('   %-5s %s  %+.2f %.2f | %+.1f %+.1f %+.1f'%(n,l,x.mean(),x.std(),*np.percentile(x,[10,50,90])))
# OURS put-back
print('\nOURS: every swing by `meets`, own mean over all swings')
chk=o[o.res>0]; print('  touched rows: max |meets-dep| %.4f ; out0-meets: mean %.3f sd %.3f'%(np.nanmax(np.abs(chk.meets-chk.dep)),(chk.out0-chk.meets).mean(),(chk.out0-chk.meets).std()))
for nm,f in (('fastballs all',lambda q:q.kind==0),('fastballs zone',lambda q:(q.kind==0)&ZN(q)),('slow all',lambda q:q.kind>0),('breaking',lambda q:q.kind==1),('off-speed',lambda q:q.kind==2)):
    x=U[f(U)].reset_index(drop=True); t=x[x.res>0].reset_index(drop=True); ms=x[x.res==0].reset_index(drop=True)
    print('  %-15s touched %+.2f (%.2f) | misses in %+.2f (%.2f) | the misses alone %+.2f (%.2f)'%(nm,*fall(t,False,'meets')[:2],*fall(x,False,'meets')[:2],*fall(ms,False,'meets')[:2]))
    s=byd(x,'meets'); print('      miss share by step',fmt([100*(x.res.values[s==j]==0).mean() if (s==j).sum()>=30 else np.nan for j in range(12)])); print('      all swings line   ',fmt([x.d.values[s==j].mean() if (s==j).sum()>=30 else np.nan for j in range(12)],'%+5.2f')); st=byd(t,'meets'); print('      touched line      ',fmt([t.d.values[st==j].mean() if (st==j).sum()>=30 else np.nan for j in range(12)],'%+5.2f')); sm=byd(ms,'meets'); print('      missed line       ',fmt([ms.d.values[sm==j].mean() if (sm==j).sum()>=30 else np.nan for j in range(12)],'%+5.2f'))
    if nm=='fastballs all':
        for j,l in ((7,'33-36'),(11,'45-48')):
            for a,qq,ss in (('touched',t,st),('missed',ms,sm),('all',x,s)): v=qq.d.values[ss==j]; print('      %s %-7s n %6d  mean %+.2f sd %.2f | p10 %+.1f p50 %+.1f p90 %+.1f'%(l,a,len(v),v.mean(),v.std(),*np.percentile(v,[10,50,90])))
# independent of the depth map: by timing (tm) bins
print('\nOURS fastballs by TIMING (tm, ms; minus = early), no depth map: mean d touched | all | missed | miss share | corr(meets,tm)')
x=U[U.kind==0]; print('   corr(meets,tm) %.3f ; R2 of meets on tm,ins,z (linear) %.3f'%(np.corrcoef(x.meets,x.tm)[0,1],1-np.linalg.lstsq(np.column_stack([np.ones(len(x)),x.tm,x.ins,x.z]),x.meets.values,rcond=None)[1][0]/((x.meets-x.meets.mean())**2).sum()))
for a,b in ((-80,-50),(-50,-40),(-40,-30),(-30,-20),(-20,-10),(-10,0),(0,10),(10,20),(20,30),(30,45),(45,80)):
    z=x[(x.tm>=a)&(x.tm<b)]; print('   tm %4d to %3d  n %6d  meets mean %5.1f | touched %+.2f | all %+.2f | missed %+.2f | miss %4.1f'%(a,b,len(z),z.meets.mean(),z.d[z.res>0].mean(),z.d.mean(),z.d[z.res==0].mean() if (z.res==0).sum()>30 else np.nan,100*(z.res==0).mean()))
