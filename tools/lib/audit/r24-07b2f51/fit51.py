# 7b2f51 (719): part 2 and 3. The check, plan.md's fit in its order, the unfitted rows, a right model's chance.   python3 -I -W ignore fit51.py   (LEVEL=1: the architect's one level; out/fit-level.txt)
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib51 import *; from scipy.optimize import least_squares
proof([ARM]); M=M_(); O=O_(ARM); F4=[3,4,5,6]; A=(0,200); U,V=(0,75),(75,200); B=base51(O); q=B[3]
RACE=[('2B <8',4,A,(0,8)),('2B 8-15',4,A,(8,15)),('SS <8',6,A,(0,8)),('SS 8-15',6,A,(8,15)),('2B 15-22',4,A,(15,22)),('SS 15-22',6,A,(15,22))]
T31=[('2B<30 soft',4,U,(0,30)),('2B<30 hard',4,V,(0,30)),('SS<30 soft',6,U,(0,30)),('SS<30 hard',6,V,(0,30))]
T32=[('2B 22-30',4,A,(22,30)),('SS 22-30',6,A,(22,30)),('2B 30-45',4,A,(30,45)),('SS 30-45',6,A,(30,45)),('feeds 22-30',F4,A,(22,30)),('feeds 30-45',F4,A,(30,45)),('four',F4,A,(0,999)),('four <75',F4,U,(0,999)),('four 75-90',F4,(75,90),(0,999)),('four 90+',F4,(90,200),(0,999)),('2B all',4,A,(0,999)),('SS all',6,A,(0,999))]
X32=[('2B <22 soft',4,U,(0,22)),('2B <22 hard',4,V,(0,22)),('SS <22 soft',6,U,(0,22)),('SS <22 hard',6,V,(0,22))]
class Rows:
    def __init__(s,R,col='two',gone=False):
        s.R=R; s.m=[M[sel(M,*r[1:])&(M.went.values if gone else True)] for r in R]; s.i=[sel(O,*r[1:]) for r in R]; w=O.went.values.astype(bool)
        s.pi=[i&w if gone else i for i in s.i]; s.T=[sh(z,z[col]) for z in s.m]; s.P=[sh(O[i],O.loc[i,col]) for i in s.pi]; s.E=np.array([best(t,p) for t,p in zip(s.T,s.P)]); s.t=np.array([t[0] for t in s.T])
Rr,R1,R2,X=Rows(RACE),Rows(T31),Rows(T32),Rows(X32); HR=Rows([('2B himself',4,A,(0,30)),('SS himself',6,A,(0,30))],'self',True); GR=Rows([(a+' gone',p,e,f) for a,p,e,f in T31],'went'); GA=Rows([('2B gone',4,A,(0,30)),('SS gone',6,A,(0,30))],'went')
def ev(k): t,g,h=full51(O,B,**k); f=lambda R,x:np.array([100*x[i].mean() for i in R.i]); return dict(race=f(Rr,t),r31=f(R1,t),r32=f(R2,t),x=f(X,t),him=np.array([100*h[i].sum()/g[i].sum() for i in HR.i]),gone=f(GR,g),ga=f(GA,g)),t
L=open(OUT+('fit-level.txt' if LEVEL else 'fit.txt'),'w')
def say(*a): s=' '.join(str(x) for x in a); print(s); print(s,file=L)
n0=near51(O,q); say('CHECK new function at today\'s numbers against fit45\'s replay, largest gap:',round(max(abs(B[0][q]-n0[0]).max(),abs(B[1][q]-n0[1]).max(),abs(B[2][q]-n0[2]).max()),6),'near balls',int(q.sum()))
K=dict(TODAY); e0,t0=ev(K)
def line(R,v,name,p=None): say('%-9s'%name,' | '.join('%s %.1f %+.1fe'%(r[0],x,(x-t)/e) for r,x,t,e in zip(R.R,v,R.t,R.E)))
for n,R,k in (('race',Rr,'race'),('3.1',R1,'r31'),('3.2',R2,'r32'),('himself',HR,'him'),('gone',GR,'gone'),('goneall',GA,'ga')):
    say(n,' | '.join('%s MLB %.1f(%.1f) played %.1f(%.1f) paper %.1f%s'%(r[0],t[0],t[1],p[0],p[1],x,' CHECK FAILS' if abs(p[0]-x)>2*p[1] else '') for r,t,p,x in zip(R.R,R.T,R.P,e0[k])))
ker=O.end.isin([4,6]).values&(O.d2.values<30); Z=O[ker].reset_index(drop=True); BZ=tuple(b[ker] for b in B); iz=lambda R:[i[ker] for i in R.i]; rz,hz=iz(Rr),iz(HR); gz=iz(GA)
def qv(k): t,g,h=full51(Z,BZ,**k); return np.array([100*t[i].mean() for i in rz]),np.array([100*h[i].sum()/g[i].sum() for i in hz]),np.array([100*g[i].mean() for i in gz])
NM=['c4','c6','g']; LO,HI=[-.3,-.3,-.5],[1.2,1.2,2.]
def race(K):
    f=lambda x:(qv({**K,**dict(zip(NM,x))})[0]-Rr.t)/Rr.E; b=None
    for s in ([.35,.25,.7],[.1,.1,.4],[.5,.4,1.2]):
        r=least_squares(f,s,bounds=(LO,HI),diff_step=.04,x_scale=[.2,.2,.5]); b=r if b is None or r.cost<b.cost else b
    J=np.array([(f(b.x+d)-f(b.x-d))/.1 for d in np.eye(3)*.05]).T; C=np.linalg.pinv(J.T@J); e=np.sqrt(np.diag(C)); c=C/np.outer(e,e)
    say('  race fit',' '.join('%s %.3f (%.3f)'%z for z in zip(NM,b.x,e)),'misfit %.1f'%(2*b.cost),'trades c4-c6 %.2f c4-g %.2f c6-g %.2f'%(c[0,1],c[0,2],c[1,2]),'slopes points per .1 s',np.round(J*Rr.E[:,None]/10,1).tolist()); return {**K,**dict(zip(NM,b.x))}
def choice(K):
    f=lambda x:(qv({**K,'b4':x[0],'b6':x[1]})[1]-HR.t)/HR.E; b=None; gr=np.arange(-1.5,1.51,.05); x=[]
    for j in (0,1):
        v=np.array([f([a,a])[j] for a in gr]); i=np.argmin(abs(v)); lo_,hi_=gr[max(0,i-1)],gr[min(len(gr)-1,i+1)]; w=np.linspace(lo_,hi_,21); vv=np.array([f([a,a])[j] for a in w]); k=np.argmin(abs(vv)); sl=(vv[-1]-vv[0])/(hi_-lo_); x.append(w[k]); say('  choice',NM[j],'%.3f (%.3f) left %+.1fe; himself at -1.5 and 1.5: %+.1fe %+.1fe'%(w[k],1/max(1e-6,abs(sl)),vv[k],v[0],v[-1]))
    return {**K,'b4':x[0],'b6':x[1]}
def show(n,K):
    e,t=ev(K); say('\n== '+n,{k:(round(v,3) if v is not None else None) for k,v in K.items()})
    for nm,R,k in (('race',Rr,'race'),('3.1',R1,'r31'),('<22',X,'x'),('3.2',R2,'r32'),('himself',HR,'him'),('gone',GR,'gone'),('goneall',GA,'ga')): line(R,e[k],nm)
    z=O[q]; p=near51(O,q,**K,parts=True); G,H,W,S=p[1],p[2],p[3],p[4]
    for w in (4,6):
        a=(z.end.values==w); say('  man',w,'real mean turn carried %.2f fed %.2f'%(S[5][a].mean(),S[6][a].mean()),'| both ways open %.0f of 100, fed of those %.0f | RO two of 100 outs: himself %.1f fed %.1f'%(100*S[1][a].mean(),100*S[0][a&S[1]].mean(),100*p[0][a&~S[0]].sum()/W[a&~S[0]].sum(),100*p[0][a&S[0]].sum()/W[a&S[0]].sum()))
    for j,w in enumerate((4,6)): a=(z.end.values==w)&G.astype(bool); say('  man',w,'near balls gone with both ways open %.0f of 100;'%(100*S[1][a].mean()),'himself at belief -1.5, 0, 1.5: %s'%[round(ev({**K,'b4':b,'b6':b})[0]['him'][j],1) for b in (-1.5,0,1.5)])
    return e,t
show('today',K)
K1=race(K); e,_=show('race 1',K1); bad=(abs(e['ga']-GA.t)>2*GA.E)&~(abs(e0['ga']-GA.t)>2*GA.E); say('gone past two errors now and not before:',bad.tolist())
def barfit(K):
    g=np.arange(-.4,.41,.02); m=[(((qv({**K,'bar':a})[2]-GA.t)/GA.E)**2).sum() for a in g]; say('  bar shift %.2f'%g[int(np.argmin(m))]); return {**K,'bar':g[int(np.argmin(m))]}
if bad.any(): K1=barfit(K1)
K2=choice(K1); show('choice 1',K2); K3=race(K2); say('race numbers moved',{k:round(K3[k]-K2[k],3) for k in NM}); e3,t3=show('race 2, the answer',K3)
K4=choice(K3); K5=race(K4); say('once more moves',{k:round(K5[k]-K3[k],3) for k in NM}); show('once more (read only)',K5)
# a right model: paper's chances as the truth for both
rg=np.random.default_rng(1); ok=[]; D=[]
for (r,m,i) in zip(R1.R,R1.m,R1.i): D.append((t3[i].mean(),[int((m.y==y).sum()) for y in sorted(m.y.unique())],[int((O.y[i]==y).sum()) for y in sorted(O.y[i].unique())]))
def dr(p,n): k=np.array([rg.binomial(a,p) for a in n]); P=k.sum()/sum(n); return P,max(np.sqrt(max(1e-4,P*(1-P))/sum(n)),np.std(k/np.array(n),ddof=1)/np.sqrt(len(n)))
for _ in range(4000): z=[(a[0]-b[0])/np.hypot(a[1],b[1]) for a,b in ((dr(p,x),dr(p,y)) for p,x,y in D)]; ok.append(all(abs(v)<=2 for v in z))
say('\na right model: all four rows of 3.1 within two errors %.0f of 100'%(100*np.mean(ok)),'| share of each row\'s balls under 22 ft, ours and MLB:',[(r[0],round(100*(O.d2[i]<22).mean()),round(100*(m.d2<22).mean())) for r,i,m in zip(R1.R,R1.i,R1.m)])
L.close()
