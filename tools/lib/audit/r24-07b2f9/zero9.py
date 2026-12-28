# 7b2f9 (633), 1: S, the barest zero: our seasons' own low balls on their exact lines from their exact starts (rec6.js). MAKE writes /root/w/s9.f32, sts9.f32, s9.pkl; READ sets the toss s9 beside the seasons; STEPS reads toss9.js.   run.py zero9.py MAKE | READ [NAME] | STEPS NAME..
import sys,numpy as np,pandas as pd; A=sys.argv[1]
C='ev la L code had foul park caught bases outs aa sp q r x1 y1 x2 y2 x3 y3 x4 y4 lean'.split(); dg=lambda x,y:np.degrees(np.arctan2(x,y)); PO=['P','C','1B','2B','3B','SS','LF','CF','RF']
if A=='MAKE':
    L=[]
    for s in (545,546,547,548,607,608,609,610): d=pd.DataFrame(np.fromfile('/root/w/s6/g8-%d.f32'%s,'f4').reshape(-1,23),columns=C); d['s']=s; L.append(d[(d.foul==0)&(d.la<9.5)&(d.park!=-1)&(d.park!=-3)&(d.r>0)&(d.x1!=0)])
    d=pd.concat(L,ignore_index=True); X=np.c_[d.ev,d.la,d.q,d.aa,d.L,d.bases,np.where(d.had>=6,d.r.clip(upper=200),d.r.clip(lower=20))]; S=np.concatenate([np.c_[dg(d['x%d'%m],d['y%d'%m]),np.hypot(d['x%d'%m],d['y%d'%m]),np.zeros(len(d)),np.zeros(len(d))] for m in (1,2,3,4)],1); X.astype('f4').tofile('/root/w/s9.f32'); S.astype('f4').tofile('/root/w/sts9.f32'); d.to_pickle('/root/w/s9.pkl'); print('plays',len(d),'through of 1,000 %.1f'%(1000*(d.had>=6).mean()))
def tab(n,t,u,w,ks):   # t truth through, u again (0..1), by group k
    v=(u-t)*1000; print('  %-22s n %7d  truth %6.1f  again %6.1f  %+5.1f (%.1f)'%(n,len(t),1000*t.mean(),1000*u.mean(),v.mean(),v.std()/len(v)**.5))
def cuts(d,t,u,who):
    f=lambda n,k:tab(n,t[k],u[k],None,None) if k.sum()>200 else None; f('all',np.ones(len(t),bool))
    print('   by who had it (as a part of the whole, of 1,000): '+' '.join('%s %+.1f'%(PO[p],1000*(u-t)[who==p].sum()/len(t)) for p in range(9)))
    for a,b in ((0,70),(70,85),(85,95),(95,130)): f('%d to %d mph'%(a,b),((d.ev>=a)&(d.ev<b)).values)
    for a,b in ((-90,-20),(-20,-5),(-5,3),(3,10)): f('launch %d to %d'%(a,b),((d.la>=a)&(d.la<b)).values)
if A=='READ':
    d=pd.read_pickle('/root/w/s9.pkl'); o=np.fromfile('/root/w/t/%s.f32'%(sys.argv[2] if len(sys.argv)>2 else 'g8-s9'),'f4').reshape(-1,28); i=o[:,0].astype(int); k=o[:,15]==0; n=np.bincount(i[k],minlength=len(d)); t9=np.bincount(i[k],(o[k,2]>=6),len(d)); ok=n>0; print('put foul of 1,000 %.1f'%(1000*(~k).mean())); e=d[ok].reset_index(drop=True); t=(e.had>=6).values*1.; u=(t9/np.maximum(n,1))[ok]; cuts(e,t,u,e.had.values.astype(int)); print('   by season',' '.join('%d %+.1f'%(s,1000*(u-t)[(e.s==s).values].mean()) for s in e.s.unique()))
    w=o[k]; h=lambda x,m:' '.join('%.1f'%(1000*(x==p).mean()) for p in range(6)); print('   had by P C 1B 2B 3B SS of 1,000: seasons',h(d.had.values,0),'| bench',h(w[:,2],0)); print('   hits of 1,000: seasons %.1f, bench %.1f; errors %.1f, %.1f'%(1000*((d.code>=8)).mean(),1000*(w[:,18]>0).mean(),1000*(d.code==7).mean(),1000*(w[:,1]==7).mean()))
if A=='STEPS':
    N={0:'the same, same draws',1:'all but the flight anew',2:'same aim, flight anew',3:'its own line where met',4:'its own line at 110 ft',5:'where met, its own flight'}
    for z in sys.argv[2:]:
        o=np.fromfile('/root/w/t/%s.f32'%z,'f4').reshape(-1,12); T=o[o[:,1]==-1]; m=int(o[:,0].max())+1; X=np.fromfile('/root/w/%s.f32'%('q' if 's9' not in z else 's9'),'f4').reshape(-1,7); t=np.full(m,np.nan); who=np.full(m,-1); f=T[:,3]==0; t[T[f,0].astype(int)]=(T[f,2]>=6); who[T[f,0].astype(int)]=T[f,2]; print('==',z)
        for s in N:
            a=o[(o[:,1]==s)&(o[:,3]==0)]; i=a[:,0].astype(int); u=(a[:,2]>=6)*1.; e=pd.DataFrame(X[i][:,:2],columns=['ev','la']); print(' step %d, %s; put foul %.1f; had by another %.1f of 1,000'%(s,N[s],1000*((o[:,1]==s)&(o[:,3]==1)).sum()/(o[:,1]==s).sum(),1000*(a[:,2]!=who[i]).mean())); (cuts(e,t[i],u,who[i]) if s in (3,4) else tab('all',t[i],u,None,None))
