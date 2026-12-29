# 7b2z: the reader's control. Runners planted with known leans on MLB's own chances (each play's own p, each runner-season's own count), read back.   python3 -I -W ignore ctl.py > out/ctl.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lean import *; from concurrent.futures import ProcessPoolExecutor as Pool
SD=np.array([.85,.6,.6,.6,.4,.5,1.1,.9]); lam=np.array([.4,.8,.7,.7,.5,.6,.3,.3]); TR=np.outer(lam,lam); TR[6,7]=TR[7,6]=.8; np.fill_diagonal(TR,1); n8=np.arange(8)
def world(q):
    seed,z=q; d=pd.read_pickle('/root/w/ex.pkl'); d=d[d.p.notna()].reset_index(drop=True); r=np.random.default_rng(seed); u,i=np.unique(d.who,return_inverse=True); k=d.kind.map({a:b for b,a in enumerate(K)}).values; S=(TR if z=='linked' else np.eye(8)); L=np.linalg.cholesky(S+1e-9*np.eye(8)); T=(r.standard_normal((len(u),8))@L.T)*SD
    lo=np.log(d.p/(1-d.p)).values+T[i,k]; sh=np.array([0.]*8); d['go']=(r.random(len(d))<1/(1+np.exp(-lo)))*1; 
    for a,kk in enumerate(K): m=k==a; e=d.go[m].mean()/d.p[m].mean(); q0=np.log(d.p[m]/(1-d.p[m])); c=np.log(d.go[m].mean()/(1-d.go[m].mean()))-np.log(d.p[m].mean()/(1-d.p[m].mean())); d.loc[m,'p']=1/(1+np.exp(-(q0+c)))
    t=R(d); C,c,Cb,cb=link(*t.parts(),boot(t.who.max()+1,200)); return z,np.diag(C)**.5,c,err(cb)
if __name__=='__main__':
    with Pool(4) as p: Z=list(p.map(world,[(100+s,z) for s in range(12) for z in ('linked','none')]))
    for z,tr in (('linked',TR),('none',np.eye(8))):
        X=[x for x in Z if x[0]==z]; sdv=np.array([x[1] for x in X]); c=np.array([x[2] for x in X]); c[abs(c)>3]=np.nan; e=np.array([x[3] for x in X]).mean(0); print('\nPLANTED',z,'| 12 leagues of three seasons'); print('  one sd, planted and read (mean of the leagues): '+', '.join('%s %.2f %.2f'%(NM[k],SD[i],np.nanmean(sdv[:,i])) for i,k in enumerate(K)))
        print('  links read, mean of the leagues (how far one league strays):'); show(np.nanmean(c,0),np.nanstd(c,0,ddof=1),[NM[k] for k in K]); 
        if z=='linked': print('  planted:'); show(tr,tr*0,[NM[k] for k in K],'%+.2f%.0s')
        o=~np.eye(8,dtype=bool); o[4]=o[:,4]=False; print('  the tag from third left out (too few open plays to read): read less planted, mean over the links %+.3f, largest %.2f; how far a league strays over the error the reader gives: %.2f'%((np.nanmean(c,0)-tr)[o].mean(),abs(np.nanmean(c,0)-tr)[o].max(),np.median((np.nanstd(c,0,ddof=1)/e)[o])))
