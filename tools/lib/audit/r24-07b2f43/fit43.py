# 7b2f43 part 2: the three levers fitted at once on paper (plan.md), then every row unfitted. Output out/fit43.txt.   python3 -I -W ignore fit43.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib43 import *
from scipy.optimize import minimize
proof(); m=M(); o=O(m); sub=o[o.la.astype('f4')<-10].copy(); G=np.concatenate([np.fromfile('/root/w/s43/t14-%d.g'%s,'f4').reshape(-1,5,5,5,4) for s in SE]); assert len(G)==len(sub); kp=(sub.l<2).values; sub=sub[kp]; G=G[kp]
KG=np.array([0,.15,.3,.45,.6]); CG=np.array([0,.1,.2,.3,.4]); YG=np.array([-.6,-.3,0,.3,.6]); n=len(sub); I=np.arange(n); ev,la,w=sub.ev.values,sub.la.values,sub.w.values; r=np.clip((-la-20)/15,0,1)
B0=G[:,0,0,2]; who0=np.where(B0[:,0]<0,6,B0[:,0]).astype(int); ok=sub.met.values>=0
print('replay, no lever: same man met it %.2f of 100, same feet (.1) %.2f'%(100*(B0[ok,0]==sub.met.values[ok]).mean(),100*(abs(B0[ok,1]-sub.ft.values[ok])<.1).mean()))
def ask(p):
    a,b,c,y=p; cut=r*np.clip(a+b*(np.clip(ev,40,85)-60)/20,0,.6); ax=[]
    for v,g in ((cut,KG),(np.full(n,c)*r,CG),(np.full(n,y),YG)): u=np.clip((v-g[0])/(g[1]-g[0]),0,4); i=np.minimum(u.astype(int),3); ax.append(((i,1-(u-i)),(i+1,u-i)))
    out=[]
    for i,u in ax[0]:
        for j,v in ax[1]:
            for k,z in ax[2]:
                f=u*v*z
                if f.max()>0: out.append((f,G[I,i,j,k]))
    return np.concatenate([f*w for f,_ in out]),np.concatenate([g for _,g in out]),len(out)
L,E,S=sub.l.values,sub.e.values,sub.s.values
class Z:
    def __init__(s,p): s.w,g,s.k=ask(p); s.who=np.where(g[:,0]<0,6,g[:,0]).astype(int); s.ft=g[:,1]; s.mar=g[:,3]; s.l,s.e,s.s=(np.tile(x,s.k) for x in (L,E,S))
    def share(s,k,j): return 100*(s.w*(k&(s.who==j))).sum()/(s.w*k).sum()
    def feet(s,l,e): k=(s.l==l)&(s.e==e)&(s.who<6)&(s.w>0); return qt(s.ft[k],s.w[k])
    def race(s): k=(s.l==1)&np.isin(s.who,[0,2,4]); return s.share(k,0)
mm=m[m.l<2]; mf=lambda l,e:qt(*[mm[(mm.l==l)&(mm.e==e)&(mm.who<6)][c] for c in ('ft','w')]); x=mm[(mm.l==1)&mm.who.isin([0,2,4])]; cs=sh(mm[mm.l==0],mm[mm.l==0].who==1); rc=sh(x,x.who==0)
T=np.array([mf(0,0)[1],mf(0,1)[1],cs[0],rc[0]]); U=np.array([1,1,max(.5,cs[1])]); R=lambda z:np.array([z.feet(0,0)[1],z.feet(0,1)[1],z.share(z.l==0,1),z.race()])
lo,hi=np.array([0,-.6,0,0]),np.array([.6,.6,.4,0])
def cost(p): p=np.append(p,0); q=np.clip(p,lo,hi); return (((R(Z(q))-T)[:3]/U)**2).sum()+1e3*((p-q)**2).sum()
fits=[minimize(cost,x0,method='Nelder-Mead',options=dict(maxfev=110,initial_simplex=np.array([x0]+[np.array(x0)+d for d in np.diag([.12,.1,.12])]))) for x0 in ([.1,0,.15],[.25,.1,.2])]; best=min(fits,key=lambda f:f.fun); p=np.append(np.clip(best.x,lo[:3],hi[:3]),0)
F=open(H_+'/out/fit43.txt','w')
def say(t): print(t); F.write(t+'\n')
say('starts end at '+' ; '.join('%s misfit %.1f'%(np.round(np.clip(f.x,lo[:3],hi[:3]),3),f.fun) for f in fits)); J=lambda v:' '.join('%.1f'%t for t in v)
V=[('none',[0,0,0,0]),('keep',[p[0],p[1],0,0]),('keep+C',[p[0],p[1],p[2],0]),('all',p),('C .4 alone',[0,0,.4,0]),('all+yield -.3',p+[0,0,0,-.3])]; A=[(k,Z(v)) for k,v in V]
say('pins (feet, feet, C share, race): MLB %s; '%J(T)+'; '.join('%s %s'%(k,J(R(z))) for k,z in A))
say('a step of each lever at the fit moves the pins (feet, feet, C share; race unpinned): '+'; '.join('%s %s'%(k,J(R(Z(p+np.array(d)))-R(A[3][1]))) for k,d in (('a +.05',[.05,0,0,0]),('b +.05',[0,.05,0,0]),('c -.1' if p[2]>.3 else 'c +.1',[0,0,-.1 if p[2]>.3 else .1,0]),('yield -.3',[0,0,0,-.3]))))
say('who, P C 1B 2B 3B SS through:')
for l in range(2):
    for e in (None,0,1,2):
        k=(mm.l==l)&((mm.e==e) if e is not None else True); d=mm[k]; say('%-20s MLB %s | '%(LB[l]+' '+(EB[e] if e is not None else 'all'),J([sh(d,d.who==j)[0] for j in range(7)]))+' | '.join('%s %s'%(t,J([z.share((z.l==l)&((z.e==e) if e is not None else True),j) for j in range(7)])) for t,z in (A[0],A[1],A[3],A[5])))
say('feet 10 50 90: '+'; '.join('%s MLB %s none %s all %s'%(LB[l]+' '+EB[e],J(mf(l,e)),J(A[0][1].feet(l,e)),J(A[3][1].feet(l,e))) for l,e in ((0,0),(0,1),(1,0),(1,1),(1,2))))
say('hits of 100 balls had, launch under -10 (paper: played plus the change in clean margins):')
h=lambda z,j:100*(z.w*(z.who==j)/(1+np.exp(np.clip(z.mar/.07,-50,50)))).sum()/(z.w*(z.who==j)).sum()
for j in (0,1,2,4):
    d=mm[mm.who==j]; q=sub[sub.who==j]; a=sh(d,d.hit); b=sh(q,q.hit); say('  %-3s MLB %.1f (%s; %.1f) t14 %.1f (%s) all %.1f'%(MEN[j],a[0],J(a[2]),a[1],b[0],J(b[2]),b[0]+h(A[3][1],j)-h(A[0][1],j)))
z0,z=A[0][1],A[3][1]; say('85 up, of 1,000 low balls, change by man: '+J([1000*((z.w*((z.e==2)&(z.who==j))).sum()-(z0.w*((z0.e==2)&(z0.who==j))).sum())/o.w.sum() for j in range(7)]))
say('balls had of 1,000 low balls: '+'; '.join('%s MLB %.1f t14 %.1f all %.1f'%(MEN[j],1000*(m.who==j).mean(),1000*(o.w*(o.who==j)).sum()/o.w.sum(),1000*((o.w*(o.who==j)).sum()+(z.w*(z.who==j)).sum()-(z0.w*(z0.who==j)).sum())/o.w.sum()) for j in range(7)))
