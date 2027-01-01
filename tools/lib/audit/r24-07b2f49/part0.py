# 7b2f49 (718): part 0. Wild throws by the throw's length, MLB beside ours, and the two forms fitted on MLB's.   python3 -I -W ignore part0.py t15 [t15n]
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib49 import *; from scipy.stats import norm
A=sys.argv[1:]; M0,O=load49(A); m=mlb49(); d=thrM(m); d['w']=1.; d['len']=d.ln; t=scaled(d[d.end>1]); Z={a:thrO(o) for a,o in O.items()}; z=Z[A[0]]
print('tracked share, wild then other:',' '.join('%s %.2f %.2f'%(NP[p],*[d[(d.end==p)&(d.wild==w)].tl.notna().mean() for w in (True,False)]) for p in F4))
a=(d.ln-d.tl)[d.end.isin(F4)&d.tl.notna()]; print('MLB written less tracked length, ft: middle %.1f, middle half %.1f to %.1f, sd %.1f; by man %s'%(a.median(),*a.quantile([.25,.75]),a.std(),' '.join('%s %.1f'%(NP[p],(d.ln-d.tl)[d.end==p].median()) for p in F4)))
b=np.hypot(z.sx_-FX,z.sy_-FX)-z.thr_ft; print('ours, recorded place less throwD: middle %.2f, middle half %.2f to %.2f'%(b.median(),*b.quantile([.25,.75])))
four=lambda q:q[q.end.isin(F4)] if 'end' in q else q
def tab(name,Q,cs,lab):
    R=[rt(q,[c(q) for c in cs]) for q in Q]
    for i,l in enumerate(lab):
        s='%-16s %-9s'%(name,l)
        for j,r in enumerate(R):
            n,v,e,ys=r[i]; star='' if j in (0,) or n==0 else ('*%.1f'%((v-R[0][i][1])/np.hypot(e,R[0][i][2])) if abs(v-R[0][i][1])>2*np.hypot(e,R[0][i][2]) else ''); s+=' | %6d %.2f (%.2f)%s'%(n,v,e,star)+(' '+' '.join('%.2f'%y for y in ys) if j==0 else '')
        print(s)
cs=[lambda q,i=i:(q.len>=LB_[i])&(q.len<LB_[i+1]) for i in range(8)]; hd='MLB tracked | MLB written | '+' | '.join(A); print('OF 100 THROWS, NOBODY ON: n value (error) years:',hd)
Q=[t,four(d)]+[q[q.end>1] for q in Z.values()]; tab('the four',Q,cs+[lambda q:q.len>0,lambda q:q.len>=120],LN+['all','120+'])
for p in F4: tab(NP[p],[q[q.end==p] for q in Q],cs+[lambda q:q.len>0],LN+['all'])
print('share of the four\'s wild throws from 120 ft up:',' '.join('%.1f'%(100*(q.w*q.wild*(q.len>=120)).sum()/(q.w*q.wild).sum()) for q in Q))
def same(q,a,b,lo,hi):   # a against b, each 5-ft slice weighted as a's throws
    q=q[(q.len>=lo)&(q.len<hi)]; g=np.digitize(q.len,np.arange(lo+5,hi,5)); w=q.w*q.wild; out=[0,0,0,0]
    for s in np.unique(g):
        A_,B_=(q.end==a)&(g==s),(q.end==b)&(g==s)
        if B_.sum()<30: continue
        n,N=q.w[A_].sum(),q.w[B_].sum(); out[0]+=w[A_].sum(); out[1]+=n*w[B_].sum()/N; out[2]+=n; out[3]+=(n/N)**2*q.wild[B_].sum()*(q.w[B_].mean())**2
    ka=((q.end==a)&q.wild).sum(); return 100*out[0]/out[2],100*out[0]/out[2]/max(1,ka)**.5,100*out[1]/out[2],100*out[3]**.5/out[2]
for a_,b_,lo,hi in ((4,6,75,105),(5,6,105,135),(4,3,45,90)): print('same length, %d to %d: '%(lo,hi)+' | '.join('%s: %s %.2f (%.2f), %s %.2f (%.2f)'%(n,NP[a_],x[0],x[1],NP[b_],x[2],x[3]) for n,x in ((n,same(q,a_,b_,lo,hi)) for n,q in zip(['MLB tracked','MLB written']+A,Q))))
P=[d[d.end==1]]+[q[q.end==1] for q in Z.values()]
for q in P: q['hf']=q.home_ft if 'home_ft' in q else np.hypot(q.sx_,q.sy_)
print('THE PITCHER (written place): MLB | '+' | '.join(A)); H=[(0,45),(45,60),(60,999)]; tab('feet from home',P,[lambda q,b=b:(q.hf>=b[0])&(q.hf<b[1]) for b in H],['<45','45-60','60+']); tab('exit speed',P,[lambda q,b=b:(q.ev>=b[0])&(q.ev<b[1]) for b in BD3],['<75','75-95','95+']); tab('length',P,cs[:6],LN[:6])
# the forms, on MLB's tracked throws of the four, fitted bands of 300 up; Hands x E.hard of ours divided out
hb=(z.hd_p*(z.end>1)).sum()/(z.end>1).sum(); x=t.len.values/100; w=t.w.values; y=t.wild.values; bs=[(c(t)).values for c in cs]; ok=[i for i in range(8) if bs[i].sum()>=300]; use=np.any([bs[i] for i in ok],axis=0); r=rt(t,bs); w1=w/ (w[use]@np.ones(use.sum()))*use.sum()
F={'i':lambda v:hb*v[0]*x**v[1],'ii':lambda v:hb*(v[1]+2*norm.sf(1/np.maximum(1e-6,v[0]*x)))}; print('ours Hands x hard, the four: %.3f; fitted bands: %s'%(hb,' '.join(LN[i] for i in ok)))
for k,v0 in (('i',[.008,1.5]),('ii',[.35,.003])):
    L=lambda v:-(w1*np.where(y,np.log(np.clip(F[k](v),1e-7,.99)),np.log(1-np.clip(F[k](v),1e-7,.99))))[use].sum() if v[0]>0 else 1e9
    s=minimize(L,v0,method='Nelder-Mead',options=dict(xatol=1e-5,fatol=1e-4,maxiter=2000)); v=s.x; q=F[k](v); mis=[(100*(w*q)[bs[i]].sum()/w[bs[i]].sum()-r[i][1])/r[i][2] for i in ok]
    h=np.array([[ (lambda e1,e2:(L(v+e1+e2)-L(v+e1-e2)-L(v-e1+e2)+L(v-e1-e2)))(np.eye(2)[i]*v[i]*.02,np.eye(2)[j]*v[j]*.02)/(4*v[i]*v[j]*.0004) for j in (0,1)] for i in (0,1)]); se=np.sqrt(np.diag(np.linalg.inv(h)))
    print('form (%s): %.5f (%.5f), %.5f (%.5f); -logL %.2f; misfit %.1f over %d bands: %s'%(k,v[0],se[0],v[1],se[1],s.fun,sum(e*e for e in mis),len(ok),' '.join('%.2f'%(100*(w*q)[bs[i]].sum()/w[bs[i]].sum()) for i in ok)))
