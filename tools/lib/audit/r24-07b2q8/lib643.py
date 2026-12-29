# 7b2q8: the logged plays of 642's arms (every man on second not forced, under two out, on an infielder's grounder), his chance of going and the fielder's of throwing at him as build642.py has them, and the rows of 642's gates for this play, weighted.
import sys,os,json,subprocess; H8=os.path.dirname(os.path.abspath(__file__)); H7=H8+'/../r24-07b2q7'; sys.path[:0]=[H7]; from lib642 import *; import lib640; from lib640 import Ph
D='/root/w/r642'; SEEDS=tuple(range(643,651)); K=30/28; C='play outs occ i pos px py T0 ev la sp L v vb F F8 seen go choice m1 s0 carry judge dive near end code park est open up ran xfer thr cov run id sdir br nout'.split()
xg,wg=np.polynomial.hermite_e.hermegauss(31); wg=wg/wg.sum(); sg=lambda x:1/(1+np.exp(-x))
def hat(x,k): x=np.clip(x,k[0],k[-1]); return np.array([np.interp(x,k,np.eye(len(k))[j]) for j in range(len(k))]).T
def arm(a,d=H7): return json.load(open('%s/arms/%s.json'%(d,a)))['BALL.second2']
def load(a,seeds=SEEDS,d=D):
    o=[]
    for s in seeds: q=pd.DataFrame(np.fromfile('%s/%s-%d.nf'%(d,a,s),'f4').reshape(-1,len(C)).astype('f8'),columns=C); q['y']=s; o.append(q)
    q=pd.concat(o,ignore_index=True); q=q[(q.i==1)&(q.la<9.5)&~q.park.isin(lib640.parks())&(q.outs<2)].reset_index(drop=True); q['who2']=q.y*1e6+q.id
    f='/root/w/ids-%d.txt'%os.getpid(); k=q[['id','v','judge']].drop_duplicates(); open(f,'w').write('\n'.join('%d %.9f %.9f'%tuple(r) for r in k.values)); u=np.array(subprocess.run(['node',H8+'/habitdraw.js','/root/w/c642',f],capture_output=True,text=True,check=True).stdout.split(),float); os.remove(f)
    q['u']=pd.Series(u,index=pd.MultiIndex.from_frame(k)).reindex(pd.MultiIndex.from_frame(q[['id','v','judge']])).values; assert q.u.notna().all()
    q['P']=q.pos.isin((1,2)); q['short']=q.pos==6; return q
def base(q,N): return np.where(q.P,hat(q.sdir.values,N['KP'])@N['P'],hat(q.sdir.values,N['KI'])@N['I'])+N['v']*(q.v.values-27.5)+N['br']*np.log(q.judge.values/.14)/np.log(.8)
def pgo(q,N,z=None): return sg((base(q,N) if z is None else z)+N['own']*q.u.values)
def pmean(z,own): return (sg(z[:,None]+own*xg[None])*wg).sum(1)
def looks(q,N): return np.where(q.short&(q.sdir<N['cut']),N['hole'],q.pos.map({1:N['look']['P'],2:N['look']['C'],3:N['look']['1B'],4:N['look']['2B'],5:N['look']['3B'],6:N['look']['SS']}).values)
def pth(q,N,sd=None,L=None):
    sd=N['sd'] if sd is None else sd; F=q.F.values; return (looks(q,N) if L is None else L)*(Ph((F-N['ask'])/sd) if sd else (F>N['ask'])*1.)
tag=lambda F:1/(1+np.exp(-np.clip(np.asarray(F)/.07,-40,40)))
def wgo(q,p0,p1): return np.where(q.open==1,np.where(q.go==1,p1/p0,(1-p1)/np.maximum(1-p0,1e-9)),1.)
def wth(q,q0,q1): return np.where((q.go==1)&(q.choice!=4),np.where(q.choice==3,q1/np.maximum(q0,1e-9),(1-q1)/np.maximum(1-q0,1e-9)),1.)
FRONT=lambda q:q.sp<=0
def rows(q,w):
    """642's rows of this play over q's plays at weights w: {name: value}; counts are a league-season of the seeds in q"""
    n=q.y.nunique(); R={}; a=q.code!=4; q=q.assign(w=w); r2=np.where(q.end==2,'held',np.where((q.end==0)&(q.choice==3),'out',np.where(q.end>2,'up','oth')))
    for st,oc in (('2',2),('23',6)):
        for o in (0,1):
            m=((q.occ==oc)&(q.outs==o)&(q.end>=0)).values; t=q.w[m].sum()
            for v in ('held','up','out'): R['%s, %d out: %s'%(st,o,v)]=100*q.w[m&(r2==v)].sum()/t
    A=q[(q.occ==2)&a]; sl=np.clip(np.digitize(A.sp,E)-1,0,9); mean=lambda x:100*(x.w*x.go).sum()/x.w.sum()
    for s in range(10): R['goes: '+N10[s]]=mean(A[sl==s])
    ow=(q.choice==3)&(q.end==0)
    for nm,ps in WHO: R['goes: '+nm]=mean(A[A.pos.isin(ps)])
    for nm,m in (('hole',A.short&(A.sp<-15)),('nearer',A.short&(A.sp>=-15))): x=A[m]; R['short, %s: own outs of 100 who go'%nm]=100*(x.w*ow.loc[x.index]).sum()/(x.w*x.go).sum()
    R['own outs']=q.w[ow].sum()*K/n; f=q[(q.occ==2)&(q.choice==3)&(q.nout==0)&(q.end!=0)]; R['the failed throw']=f.w[f.m1>0].sum()*K/n; R['... scored a hit']=f.w[f.m1<=0].sum()*K/n
    A=A.assign(sl=sl); A['cell']=np.where(A.P,10+np.clip(A.sl,2,8),A.sl); g=A.groupby('cell'); A['x']=A.go-A.cell.map((A.w*A.go).groupby(A.cell).sum()/g.w.sum()); c1,c2=np.quantile(A.v,[1/3,2/3]); B=A[A.sp<=0]; d=lambda x:(x.w*x.x).sum()/x.w.sum(); R['fast less slow, in front']=100*(d(B[B.v>c2])-d(B[B.v<=c1]))
    A['e']=A.w*A.x; g=A.groupby('who2'); s,e2,W,W2=g.e.sum(),(A.e**2).groupby(A.who2).sum(),g.w.sum(),(A.w**2).groupby(A.who2).sum(); R['between runners']=sd((s**2-e2).sum()/(W**2-W2).sum()); return R
def bys(q,w): return pd.DataFrame({s:rows(q[(q.y==s).values],w[(q.y==s).values]) for s in sorted(q.y.unique())})
COUNT=('own outs','the failed throw','... scored a hit')
def se(T):
    v=T.std(axis=1,ddof=1).copy()
    for k in COUNT: v[k]=max(v[k],max(T.loc[k].mean(),0)**.5)
    return v/T.shape[1]**.5
