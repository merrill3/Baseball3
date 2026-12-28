# 7b2h6 (602), 7: can the flight's own numbers mend the shape? One linear step, then flown for real.   python3 -W ignore fit.py
from lib6 import *; from scipy.optimize import lsq_linear
from parts import curve,use
g4=json.load(open(HERE+'/../r24-07b2h4/arms/g4.json')); B0={'BALL.drag':g4['BALL.drag'],'BALL.lift':.002626,'BALL.bend.u0':10.89,'BALL.bend.a':.5169,'BALL.bend.k':.6417,'BALL.bend.W':27.68,'BALL.bend.drag':.571,'BALL.bend.sat':.6807,'BALL.bend.m':1.472}; ST=dict(zip(B0,(.00003,.0001,1.5,.1,.08,3,.08,.12,.2))); AT=10.51
D=pd.read_pickle(TMP+'/pair.pkl'); D=D[(D.ev0>=90)&(D.la0>=14)].reset_index(drop=True); s=pd.read_pickle(TMP+'/s0.pkl') if os.path.exists(TMP+'/s0.pkl') else fly(draws(D,5).assign(spinZ=0.,cutZ=0.,dragZ=0.,airZ=0.),'s0',parks=1).s0; s.to_pickle(TMP+'/s0.pkl'); D['s0']=s
def go(d,q,seed=None,**k):   # q: numbers; by: backspin lost for each degree started to the pull side of 10.5, put in through the climb the flight reads
    v=dict(B0,**{a:b for a,b in q.items() if a!='by'}); x=draws(d,seed) if seed else d.assign(la=d.la0,ev=d.ev0,spinZ=0.,cutZ=0.,dragZ=0.,airZ=0.); x['aa']=d.aa+q.get('by',0.)*(d.s0-AT)/v['BALL.bend.a']; return fly(x,'fit',levers={a:b for a,b in v.items()},**k)
LB=[14,18,22,26,30,35,40,45,50,61]; DB=[-45,-30,-15,0,15,30,45.1]; EB=[90,97,104,125]; cell=(np.digitize(D.la0,LB)-1)*100+(np.digitize(D.p,DB)-1)*10+np.digitize(D.ev0,EB)-1
S=D.sample(60000,random_state=1).index; dS=D.loc[S].reset_index(drop=True); cS=cell[S]; b=go(dS,{},parks=1); J={}; Jt={}
for n,h in list(ST.items())+[('by',.1)]: z=go(dS,{n:B0.get(n,0)+h},parks=1); J[n]=pd.Series((z.r-b.r).values).groupby(cS).median(); Jt[n]=pd.Series((z.t-b.t).values).groupby(dS.la0.values//5).median()
J=pd.DataFrame(J); Jt=pd.DataFrame(Jt).loc[3:11]
def miss(d,A,y,floor=80):
    m=d.y.isin(y)&(d.park!='COL'); g=(A-d.B)[m].clip(-60,60); lv=g[d.la0[m].between(20,40)].groupby(d.y[m]).mean(); c=cell[m.values]; k=pd.Series(c,index=g.index); u=pd.concat([(A[m]).groupby(k).median()-d.B[m].groupby(k).median(),g.groupby(k).agg(['size','std'])],axis=1); u.columns=['gap','n','sd']; u=u[u.n>=floor]; u['gap']-=np.average(d.y[m].map(lv)); u['se']=1.25*u.sd*1.2/np.sqrt(u.n); return u,lv
W=lambda u:(np.sqrt(np.average(u.gap**2,weights=u.n)),np.sqrt(np.average(np.maximum(u.gap**2-u.se**2,0),weights=u.n)))
o0=go(D,{},seed=81,parks=4); A0=o0.r-D.yard; U,lv=miss(D,A0,(2024,2025)); names=list(J.columns)
def fit(free,wt=.03):
    u=U[U.index.isin(J.index)]; w=1/np.sqrt(1.5**2+u.se**2); X=J.loc[u.index,free].values; lvl=np.average(X,axis=0,weights=u.n); X=(X-lvl)*w.values[:,None]; T_=Jt[free].values/wt; R=np.diag(np.full(len(free),.35)); M=np.r_[X,T_,R]; y=np.r_[-(u.gap-np.average(u.gap,weights=u.n))*w,np.zeros(len(T_)+len(free))]; r=np.linalg.lstsq(M,y,rcond=None)[0]; return {n:float(B0.get(n,0)+r[i]*dict(ST,by=.1)[n]) for i,n in enumerate(free)}
tot={2024:123045,2025:123657,2026:123022}
def tell(nm,q):
    o=go(D,q,seed=81,parks=4); A=o.r-D.yard; print('\n## '+nm,{a.split('.')[-1] if a!='BALL.drag' else 'BALL.drag':round(v,6) for a,v in q.items()})
    for y in ((2024,2025),(2026,)): u,l=miss(D,A,y); print('  %s shape, ft off by cells: %.2f (noise out %.2f); level %s'%(y,*W(u),{a:round(b,1) for a,b in l.items()}))
    c=D.park!='COL'; print('  pulled past 30 less center (0 to 15) at launch 30 to 45, ours less MLB\'s: %+.1f'%((A-D.B)[c&(D.p>30)&D.la0.between(30,45)].median()-(A-D.B)[c&D.p.between(0,15)&D.la0.between(30,45)].median()),'| time in the air, change by launch 15 20 .. 60, s:',T((o.t-o0.t).groupby(D.la0//5).mean(),'%+.2f'))
    H=100*(o.hrs-D.hr); print('  homers of 100 fair at the same ball, less MLB:',{y:round(H[D.y==y].sum()/tot[y],2) for y in tot},'| hard flies, left to right opposite to pulled:',T([H[(D.ev0>=95)&D.la0.between(20,40)&(D.p>=a)&(D.p<b)].mean() for a,b in zip(DB,DB[1:])],'%+5.1f'),'| over 40, 98 up %+.1f'%H[(D.la0>=40)&(D.ev0>=98)].mean()); return o
base=tell('today',{}); own=['BALL.bend.u0','BALL.bend.a','BALL.bend.k','BALL.bend.W','BALL.bend.drag','BALL.bend.sat','BALL.bend.m','BALL.lift','BALL.drag']
q1=fit(own); tell('the flight\'s own numbers',q1); q2=fit(['by','BALL.bend.a']); tell('by and a',q2); q3=fit(['by']+own); tell('all with by',q3)
for p in (1.005,1.01): tell('today with the level: drag x %.3f'%p,{'BALL.drag':B0['BALL.drag']*p})
