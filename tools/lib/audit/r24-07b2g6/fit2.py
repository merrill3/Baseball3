# 7b2g6 link 2's sizing: the glance and the spread round the collision's own direction, on MLB's chance of a foul by turn and where the bat points. Link 1's words frozen (W1).   HOW= W1=out/w1-D5s.json python -W ignore fit2.py NAME WORDS   (cu,su,ct,st,ce: the glance's cuts and slopes; sd, at: spread and middle round the direction; kg: how much of the collision's own turn sideways; lu, lt: cH's lean by direction)
from fit1 import *; from foul2 import tab,U2; from scipy.special import ndtr
V0=dict(ce=-.0317,cu=1.529,su=2.675,ct=1.6758,st=1.835,sd=10.,at=0.,kg=1.,ka=1.,lu=0.,lt=0.,jam=0.); HV=dict(ce=.1,cu=.05,su=.3,ct=.05,st=.3,sd=1.,at=1.,kg=.1,ka=.05,lu=.03,lt=.03,jam=1.)
def ready2(n=300000,s=1,a='g8',s0=70,W1=None):
    X=ours6(a,s0=s0); bend(X); x,D=ready1(X,n,s); W=dict(W0,**json.load(open(W1 or ME6+'/'+os.environ.get('W1','out/w1-D5s.json')))); u,xx,di,sp,la=turn1(x,D,W); x['u']=u; x['xx']=xx; x['di']=di; fl=turn1(x,D,dict(W0))[3]; x['sp']=sp*np.where(x.ev.notna()&(x.r>1),np.clip(x.ev/fl,.4,1.1),1.) if os.environ.get('LOSS','1')=='1' else sp; x['ln']=la
    b=lambda l:np.clip(np.digitize(l,[-20,0,10,20,30,40,50,60,70]),0,9); r=(X.r>1)&(abs(X.land)>45); k=b(X.la0); A=np.bincount(k[r&(X.c==2)],minlength=10)/np.maximum(np.bincount(k[r],minlength=10),1); x['ct']=A[b(la)]; return x,D,W
LC=[5,12,20,30,45,60]; PC=np.arange(-85,86,10.); CV={}
def bend(X):   # the game's own flight: degrees sideways between the bat and the landing, by launch and direction; and the direction off the bat that lands on each line
    q=X[(X.r>1)&X.land.notna()]; c=(q.land-q.p).values; l=np.digitize(q.la0,LC); T_=[]
    for i in range(7):
        g=[]
        for p in PC: j=(l==i)&(abs(q.p.values-p)<7); g.append(np.median(c[j]) if j.sum()>40 else np.nan)
        g=pd.Series(g).interpolate(limit_direction='both').values; T_.append(g)
    CV['t']=np.array(T_); f=np.linspace(-85,85,681); CV['hi']=np.array([f[np.argmin(abs(f+np.interp(f,PC,t)-45))] for t in T_]); CV['lo']=np.array([f[np.argmin(abs(f+np.interp(f,PC,t)+45))] for t in T_])
def bent(p,la):
    l=np.digitize(la,LC); o=np.array(p,float)
    for i in range(7): j=l==i; o[...,j]=p[...,j]+np.interp(p[...,j],PC,CV['t'][i])
    return o
def way(x,V): return V['at']+x.ad0.values*V['ka']+V['kg']*(x.di.values-x.ad0.values)
def pfoul(x,V):
    K=[V['ce'],V['cu'],V['su'],V['ct'],V['st'],V['lu'],V['lt']]; g=glance(K,x.xx.values,x.ad0.values); p=way(x,V); s=V['sd']*(1+V.get('sl',0.)*(np.clip(1-x.sp.values/(1.23*x.bat0.values+.2116*x.v.values),0,.7)-.2)); s=np.maximum(s,1); l=np.digitize(x.ln.values,LC); p=p+V.get('af',0.)*(x.front0.values-30)/10; ins=ndtr((CV['hi'][l]-p)/s)-ndtr((CV['lo'][l]-p)/s); behind=np.abs(((x.di.values+180)%360)-180)>90; out=np.where(behind,1.,1-ins); return g+(1-g)*out*(1-x.ct.values),g
def res2(f,n,F,N): p,q=(f+.5)/(n+1),(F+.5)/(N+1); return (p-q)/np.sqrt(q*(1-q)+.01)*np.sqrt(N/N.sum())*100
def tab2(x,p): k=np.digitize(x.ad,AB)*11+np.digitize(x.u,U2); return np.bincount(k,p,77),np.bincount(k,minlength=77)
if __name__=='__main__':
    NM,WD=ARG[1],[w for w in ARG[2].split(',') if w!='-']; x,D,W=ready2(); E=EVEN(); T0=tab(E); V1=dict(V0,**{k:v for k,v in (json.load(open(ME6+'/'+os.environ['W3'])) if os.environ.get('W3') else {}).items() if k in ('at','sd','kg','ka','sl','af')}); V1.update(json.loads(os.environ.get('SET2','{}'))); mk=lambda v:dict(V1,**{w:float(q) for w,q in zip(WD,v)}); F=lambda v:res2(*tab2(x,pfoul(x,mk(v))[0]),*T0); v,h=np.array([V1[w] for w in WD]),np.array([HV[w] for w in WD]); f0=F(v); v,f=gn(F,v,h) if WD else (v,f0); V=mk(v); json.dump(V,open(ME6+'/out/w2-%s.json'%NM,'w'))
    p,g=pfoul(x,V); q=mlb6((2025,),HOW); a,n=tab2(x,p); print('## %s (%s): start %.0f fit %.0f odd %.0f 2025 %.0f | fouls of 100 touched %.1f (MLB %.1f), glanced %.1f |'%(NM,HOW,(f0**2).sum(),(f**2).sum(),(res2(a,n,*tab(pd.concat([mlb6((2024,),HOW,1),mlb6((2026,),HOW,1)])))**2).sum(),(res2(a,n,*tab(q))**2).sum(),100*p.mean(),100*(q.w*(q.c==1)).sum()/q.w.sum(),100*g.mean()),{w:round(V[w],4) for w in WD})
    A,N=tab(q); d=100*(a/np.maximum(n,1)-A/np.maximum(N,1)); d[(n<150)|(N<150)]=np.nan; [print('     ',' '.join('%5.0f'%z for z in d.reshape(7,11)[i])) for i in range(7)] if os.environ.get('SHOW') else 0
    k=np.digitize(x.front,DB); k2=np.digitize(q.front,DB); print('   by depth',T([100*p[k==i].mean() for i in range(6)],'%.0f'),' MLB',T([100*(q.w*(q.c==1))[k2==i].sum()/q.w[k2==i].sum() for i in range(6)],'%.0f'))
