import sys; sys.path.insert(0,"/tmp/claude-0/s/436410762147/scratchpad/v35/hands")
from lib import *
a,d=load(); t=np.percentile(d.ins,[100/3,200/3]); d['side']=np.digitize(d.ins,t); SN=['out','mid','in']; tx=np.percentile(d.ix,[100/3,200/3]); d['xs']=np.digitize(d.ix,tx); XN=['near','mid','far']
print('ins tercile cuts ft (+ = inside): %.3f %.3f | ix tercile cuts in: %.1f %.1f'%(*t,*tx)); L=(('low',low(d)),('10-25',mid(d)))
def inter(q,key,y='h',turn=True): # band effects by group in one fit; returns b23 by group, errors, and hi-less-lo with error
    k=q[key].values; B=[(q.b==0)*1.,q.b.isin([1,2])*1.,(q.b==4)*1.,(q.b==5)*1.]; X=np.column_stack([B[j]*(k==g) for g in range(3) for j in range(4)])
    Z=dm(np.column_stack([X,q[y].values]),[cells(q,turn,[k])]); X,yy=Z[:,:-1],Z[:,-1]; A=np.linalg.pinv(X.T@X); b=A@X.T@yy; e=yy-X@b; S=pd.DataFrame(X*e[:,None]).groupby(q.who.values).sum().values; V=A@(S.T@S)@A
    i=[1,5,9]; c=np.zeros(12); c[9]=1; c[1]=-1; return b[i],np.sqrt(np.diag(V))[i],c@b,np.sqrt(c@V@c),b.reshape(3,4),np.sqrt(np.diag(V)).reshape(3,4)
print('\nP2 RAW share 95 up by band (no holding), by pitch side; and n')
for nm,q in L:
    for s in (0,1,2): g=q[q.side==s]; r=g.groupby('b').h.agg(['mean','size']); se=[np.sqrt(g[g.b==j].groupby('who').h.apply(lambda v:(v-r['mean'][j]).sum()).pow(2).sum())/r['size'][j] for j in range(6)]; print('  %-5s %-3s'%(nm,SN[s]),T(r['mean'],'%.1f'),'| err',T(se,'%.1f'),'| n',list(r['size']),'| mean lost',T(g.groupby('b').lost.mean(),'%.3f'))
for key,N,lab in (('side',SN,'pitch side (ins terciles)'),('xs',XN,'intercept_x terciles (near = close to body)')):
    print('\nP2 HELD (speeds+turn), by %s: bands 1, 2+3, 5, 6 less band 4'%lab)
    for nm,q in L:
        b,s,df,ds,bb,ss=inter(q,key); 
        for g in range(3): print('  %-5s %-4s'%(nm,N[g]),T(bb[g]),'| err',T(ss[g],'%.1f'),'| n bands2+3 %d, band4 %d'%(((q[key]==g)&q.b.isin([1,2])).sum(),((q[key]==g)&(q.b==3)).sum()))
        print('  %-5s bands 2+3: %s less %s = %+.1f (err %.1f)'%(nm,N[2],N[0],df,ds)); b,s,df,ds,_,_=inter(q,key,'lost'); print('  %-5s same on speed lost x100: %s | err %s | %s less %s %+.2f (%.2f)'%(nm,T(100*b,'%+.2f'),T(100*s,'%.2f'),N[2],N[0],100*df,100*ds))
        print('     by year:',' ; '.join('%d %s d=%+.1f(%.1f)'%(y,T(inter(g,key)[0]),*inter(g,key)[2:4]) for y,g in q.groupby('y')),'\n     by hand:',' ; '.join('%s %s d=%+.1f(%.1f)'%('RHB' if y else 'LHB',T(inter(g,key)[0]),*inter(g,key)[2:4]) for y,g in q.groupby('R')))
print('\nP2 SECOND: ins > +.5 ft and < -.5 ft, speeds+turn held, bands 1, 2+3, 5, 6 less 4')
for nm,q in L:
    for w,g in (('in>.5',q[q.ins>.5]),('out<-.5',q[q.ins<-.5])): b,s=b23(g); print('  %-5s %-8s'%(nm,w),T(b),'| err',T(s,'%.1f'),'| n',len(g),'n b2+3',int(g.b.isin([1,2]).sum()))
print('\nP3 slope of speed lost per 3 in of intercept_x NEARER the body (predicted +.04 to +.08 in bands 2,3)')
def sl(g,fes=None,ctrl=None,iv=False):
    x=-g.ix.values/3.; cols=[x]+([ctrl] if ctrl is not None else [])+([g.ins.values] if iv else []); Z=dm(np.column_stack(cols+[g.lost.values]),fes) if fes else np.column_stack(cols+[g.lost.values])-np.column_stack(cols+[g.lost.values]).mean(0)
    if iv:
        x,z,y=Z[:,0],Z[:,-2],Z[:,-1]; b=(z@y)/(z@x); e=y-x*b; S=pd.Series(z*e).groupby(g.who.values).sum(); return b,np.sqrt((S**2).sum())/abs(z@x)
    X,y=Z[:,:-1],Z[:,-1]; A=np.linalg.pinv(X.T@X); b=A@X.T@y; e=y-X@b; S=pd.DataFrame(X*e[:,None]).groupby(g.who.values).sum().values; return b[0],np.sqrt(np.diag(A@(S.T@S)@A))[0]
for nm,q in L:
    for w,g in (('bands 2+3',q[q.b.isin([1,2])]),('band 2',q[q.b==1]),('band 3',q[q.b==2]),('band 1',q[q.b==0]),('band 4',q[q.b==3]),('band 5',q[q.b==4]),('band 6',q[q.b==5])):
        c=cells(g); wf=pd.factorize(g.who)[0]; r=[sl(g),sl(g,[c]),sl(g,[c],g.dep.values),sl(g,[c,wf],g.dep.values),sl(g,[c],g.dep.values,iv=True)]
        print('  %-5s %-9s n %6d | raw %+.4f (%.4f) | cells %+.4f (%.4f) | +depth %+.4f (%.4f) | +batter %+.4f (%.4f) | IV by pitch side %+.4f (%.4f)'%((nm,w,len(g))+tuple(v for p in r for v in p)))
        if w=='bands 2+3': print('        cells held, by year:',' '.join('%d %+.4f(%.4f)'%((y,)+sl(x,[cells(x)])) for y,x in g.groupby('y')),'| by hand:',' '.join('%s %+.4f(%.4f)'%(('RHB' if y else 'LHB',)+sl(x,[cells(x)])) for y,x in g.groupby('R')))
print('P3 POST (bins chosen now): bands 2+3, mean speed lost / share 95 up / n by intercept_x bin  <24,24-27,...,>48')
for nm,q in L:
    g=q[q.b.isin([1,2])]; k=np.digitize(g.ix,np.arange(24,49,3)); r=g.groupby(k).agg(l=('lost','mean'),h=('h','mean'),n=('h','size'),p90=('lost',lambda v:np.percentile(v,90))); print('  %-5s lost'%nm,T(r.l,'%.3f'),'\n        p90 ',T(r.p90,'%.3f'),'\n        hard',T(r.h,'%.1f'),'\n        n   ',list(r.n))
    g=q[q.b==3]; k=np.digitize(g.ix,np.arange(24,49,3)); r=g.groupby(k).agg(l=('lost','mean'),h=('h','mean')); print('  %-5s band 4 lost'%nm,T(r.l,'%.3f'),'| hard',T(r.h,'%.1f'))
print('\nP4 rival. bands 1, 2+3, 5, 6 less 4, speeds+turn held: base | + intercept_x cells (3 in) | + ad, ad^2 terms | outside tercile only, + ad^2')
print('   attack direction by band (mean, sd), low:',' | '.join('%.1f %.1f'%(g.ad.mean(),g.ad.std()) for _,g in low(d).groupby('b')))
for nm,q in L:
    b0,s0=b23(q); b1,s1=b23(q,extra=[np.round(q.ix/3)]); A2=[q.ad.values,q.ad.values**2/100.]; b2,s2=b23(q,addX=A2); o=q[q.side==0]; b3,s3=b23(o,addX=[o.ad.values,o.ad.values**2/100.]); b4,s4=b23(q,extra=[np.round(q.ix/3)],addX=A2)
    print('  %-5s base %s (err %s)\n        +ix   %s (err %s)\n        +ad,ad2 %s (err %s) ; ad coef %+.2f (%.2f) per deg, ad^2 coef %+.2f (%.2f) per 100 deg^2\n        outside only +ad,ad2: %s (err %s) ; ad^2 %+.2f (%.2f)\n        +ix +ad,ad2: %s (err %s); ad^2 %+.2f (%.2f)'%(nm,T(b0),T(s0,'%.1f'),T(b1),T(s1,'%.1f'),T(b2[:4]),T(s2[:4],'%.1f'),b2[4],s2[4],b2[5],s2[5],T(b3[:4]),T(s3[:4],'%.1f'),b3[5],s3[5],T(b4[:4]),T(s4[:4],'%.1f'),b4[5],s4[5]))
    g=q[q.b.isin([1,2])]; bb,ss=fit(np.column_stack([g.ad.values,g.ad.values**2/100.]),g.h.values,[cells(g,True,[np.round(g.ix/3),np.round(g.dep/2)])],g.who.values); print('        inside bands 2+3, cells + ix + depth(2 in) held: hard share on ad %+.2f (%.2f), ad^2/100 %+.2f (%.2f)'%(bb[0],ss[0],bb[1],ss[1]))
print('\nP5 speed lost 10 / 50 / 90 pct by band, inside and outside terciles (batter bootstrap errors, 100 draws)')
rng=np.random.default_rng(5)
for nm,q in L:
    for s in (2,0):
        g=q[q.side==s]; gi=g.groupby('who').indices; ids=np.array(list(gi)); lo=g.lost.values; bb=g.b.values; f=lambda i:np.array([np.percentile(lo[i][bb[i]==j],[10,50,90]) for j in range(6)]); base=f(np.arange(len(g))); R=np.std([f(np.concatenate([gi[k] for k in rng.choice(ids,len(ids))])) for _ in range(100)],0,ddof=1)
        for i,p in enumerate((10,50,90)): print('  %-5s %-3s p%d'%(nm,SN[s],p),T(base[:,i],'%.3f'),'| err',T(R[:,i],'%.3f'))
        print('  %-5s %-3s share clipped at 0: %s'%(nm,SN[s],T([100*(lo[bb==j]<=0).mean() for j in range(6)],'%.1f')))
print('\nP6 confounds: bands 2+3 less band 4, low, speeds+turn held, adding fixed effects; all | in | out | in less out (errors in quadrature)')
d['ptg']=np.where(d.pt.isin(['FF','SI','FC']),0,np.where(d.pt.isin(['CH','FS','FO','SC']),2,1)); d['zc']=np.round(d.z/.5); d['cnt']=d.balls*3+d.strikes; L=(('low',low(d)),('10-25',mid(d)))
for nm,q in L:
    wf=lambda g:pd.factorize(g.who)[0]
    for lab,mk in (('base',lambda g:[]),('+pitch type group',lambda g:[g.ptg.values]),('+height',lambda g:[g.zc.values]),('+count (12)',lambda g:[g.cnt.values]),('+pitcher hand',lambda g:[g.pR.values*1]),('+batter',lambda g:[wf(g)]),('+all five',lambda g:[g.ptg.values*1000+g.zc.values*20+g.cnt.values+500*g.pR.values,wf(g)])):
        r=[b23(g,morefe=mk(g)) for g in (q,q[q.side==2],q[q.side==0])]; print('  %-5s %-18s %+.1f (%.1f) | %+.1f (%.1f) | %+.1f (%.1f) | %+.1f (%.1f)'%(nm,lab,r[0][0][1],r[0][1][1],r[1][0][1],r[1][1][1],r[2][0][1],r[2][1][1],r[1][0][1]-r[2][0][1],np.hypot(r[1][1][1],r[2][1][1])))
    for lab,g in (('fastballs 90 up',q[(q.ptg==0)&(q.mph>=90)]),('breaking',q[q.ptg==1]),('offspeed',q[q.ptg==2])):
        r=[b23(x) for x in (g,g[g.side==2],g[g.side==0])]; print('  %-5s only %-13s %+.1f (%.1f) | %+.1f (%.1f) | %+.1f (%.1f) | n %d'%(nm,lab,r[0][0][1],r[0][1][1],r[1][0][1],r[1][1][1],r[2][0][1],r[2][1][1],len(g)))
print('\nP6 turn by band, low: sd; 10/50/90; share inside band 4\'s 10-90 range'); q=low(d); lo4,hi4=np.percentile(q.turn[q.b==3],[10,90])
for s,g in (('all',q),('in',q[q.side==2]),('out',q[q.side==0])): print('  %-3s sd'%s,T(g.groupby('b').turn.std(),'%.1f'),'| p10',T(g.groupby('b').turn.quantile(.1),'%.0f'),'| p50',T(g.groupby('b').turn.quantile(.5),'%.0f'),'| p90',T(g.groupby('b').turn.quantile(.9),'%.0f'),'| in band-4 range',T(100*g.turn.between(lo4,hi4).groupby(g.b).mean(),'%.0f'))
g=q[q.turn.between(lo4,hi4)]; b,s=bands6(g); print('  held result on balls inside band 4\'s 10-90 turn range (%.0f to %.0f):'%(lo4,hi4),T(b),'| err',T(s,'%.1f'))
b,s=bands6(q,extra=[np.round(q.aa/5)]); print('  POST: climb (5 deg cells) held as well as turn:',T(b),'| err',T(s,'%.1f')); k=pd.factorize(pd.MultiIndex.from_arrays([np.round(q.bs/3),np.round(q.mph/4),np.round(q.u/2)]))[0]
X=np.column_stack([(q.b==j)*1. for j in (0,1,2,4,5)]); b,s=fit(X,q.h.values,[k],q.who.values); print('  POST: turn in 2 deg cells:',T(np.insert(b,3,0)),'| err',T(np.insert(s,3,0),'%.1f'))
print('  climb and launch, mean by band, low:',T(q.groupby('b').aa.mean(),'%.1f'),'|',T(q.groupby('b').la.mean(),'%.1f'))
