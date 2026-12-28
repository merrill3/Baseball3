# 7b2g3 part 2b: our touched (or fair) balls given MLB's picking: each weighed by MLB's chance of touching (or of a fair ball) over ours, same bat and pitch, both told by boosted trees; then the open rows read again.   ERR=1 python -W ignore weigh.py
from sw3 import *; from sklearn.ensemble import HistGradientBoostingClassifier as HG; E_=float(os.environ.get('ERR','1'))
F=['t','pr','ins','z','v','gap','vz','tow','strikes','balls','ad','aa','front','dv','avgb']; X=our(err=E_); M=mlbs(); L=mlb()
def tree(d,seed=0): return HG(max_iter=250,learning_rate=.08,max_leaf_nodes=63,min_samples_leaf=200,l2_regularization=5,categorical_features=[0,1],early_stopping=False,random_state=seed).fit(d[F].values,d.c.values)
def both(x,s=0):   # our own chances, each half told by the other
    h=((x.yr*2+x.game.astype(int)%2)%2==0).values; p=np.zeros((len(x),3)); a,b=tree(x[h],s),tree(x[~h],s); p[~h]=a.predict_proba(x[~h][F].values); p[h]=b.predict_proba(x[h][F].values); return p
def wq(v,q,w): i=np.argsort(v); c=np.cumsum(w[i]); return np.interp(np.array(q)*c[-1],c,v[i])
def hs(b,v,w,least=100):   # spread between hitters, luck taken off
    d=pd.DataFrame(dict(b=b,v=v,w=w,vw=v*w,w2=w*w)); g=d.groupby('b').agg(W=('w','sum'),S=('vw','sum'),n=('w','size'),W2=('w2','sum')); g=g[g.n>=least]; m=(g.S/g.W); d=d[d.b.isin(g.index)]; r=d.v-d.b.map(m); s2=(d.w*r*r).groupby(d.b).sum()/g.W; return np.sqrt(max(0,m.var()-(s2*g.W2/g.W**2).mean()))
HB=[-9,1.9,2.4,2.9,9]; DVB=[-99,-6.2,-2.6,.6,3.2,5.4,99]; AVB=[0,67,69.5,72,74.5,99]
def rows(d,w,fw=None):   # d: swings; w: weight of a touched ball; fw: of a fair one (else w)
    o={}; tc=(d.c>0).values; f=(d.c==2).values; fw=w if fw is None else fw; ad,z,la,ev=d.ad.values,d.z.values,d.la.values,d.ev.values; R=d.R.values; kp=ev/(1.23*d.bat.values+.2116*d.v.values)
    for rr,s in ((True,'R'),(False,'L')):
        for n,k,ww in (('touched',tc,w),('fair 85 up',f&(ev>=85),fw),('low hard fair',f&(ev>=85)&(la<=9),fw)):
            i=k&(R==rr); g=np.digitize(z,HB[1:-1]); o['direction by height, %s %s'%(n,s)]=np.array([wq(ad[i&(g==j)],[.5],ww[i&(g==j)])[0] for j in range(4)]); o['high pitches of 100, %s %s'%(n,s)]=np.array([100*ww[i&(z>2.5)].sum()/ww[i].sum()])
    i=f&np.isfinite(kp)
    for n,c,b in (('own speed',d.dv.values,DVB),('usual bat',d.avgb.values,AVB)):
        g=np.digitize(c,b[1:-1]); o['kept x1000, middle, by '+n]=np.array([1000*wq(kp[i&(g==j)],[.5],fw[i&(g==j)])[0] for j in range(len(b)-1)]); o['kept x1000, 90th, by '+n]=np.array([1000*wq(kp[i&(g==j)],[.9],fw[i&(g==j)])[0] for j in range(len(b)-1)])
    b=(d.batter.astype(int).astype(str)+'-'+d.yr.astype(str)).values; o['hitters\' spread, exit']=np.array([hs(b[i],ev[i],fw[i])]); o['hitters\' spread, kept x1000']=np.array([hs(b[i],1000*kp[i],fw[i])])
    i=tc&(d.ins.values>.7); t=d.t.values; o['fouls of 100 touched, inner edge, by kind']=np.array([100*w[i&(t==k)&~f].sum()/w[i&(t==k)].sum() for k in range(8)]); o['fouls of 100 touched, all']=np.array([100*w[tc&~f].sum()/w[tc].sum()])
    return o
def shape(d,fw,yrs): 
    o={}
    for rr,s in ((True,'R'),(False,'L')): i=((d.c==2)&(d.ev>=85)&(d.la<=9)&(d.R==rr)&(d.land.abs()<=45)&~d.parkname.str.contains('Mile|Denver|Colorado')).values; h=H(d.land.values[i],fw[i]); o[s]=[abs(h-H(sel(L[L.yr==y],'low','85 up',rr).land)).sum()/2 for y in yrs]
    return o
def usual(a,b): return np.sqrt(((a-b)**2).mean())
if __name__=='__main__':
    one=np.ones(len(X)); P=both(X); po=1-P[:,0]; g=np.digitize(po,np.quantile(po,np.arange(.1,1,.1))); print('our own chances told, by tenth: told',T([100*po[g==i].mean() for i in range(10)],'%.0f'),'got',T([100*(X.c.values[g==i]>0).mean() for i in range(10)],'%.0f'))
    # controls: seeds 104, 105 pick for 106, 107 (zero); then a known picking put in
    A,B=X[X.yr<106].reset_index(drop=True),X[X.yr>=106].reset_index(drop=True); PB=both(B)
    def pick(tr): q=tree(tr).predict_proba(B[F].values); return np.clip((1-q[:,0])/(1-PB[:,0]),.05,20),np.clip(q[:,2]/PB[:,2],.05,20)
    r0=rows(B,np.ones(len(B))); r=np.random.default_rng(3); kk=lambda d,u:(d.c.values>0)&(u<np.clip(.25*((d.aa-9)/8)*((2.4-d.z)/.6>0)+.12*(d.dv<-3),0,.6)); u=r.random(len(A)); A2=A.copy(); A2.loc[kk(A,u),'c']=0; B2=B.copy(); B2.loc[kk(B,r.random(len(B))),'c']=0; rt=rows(B2,np.ones(len(B2)))
    z1,z2=pick(A),pick(A2); rz,rk=rows(B,z1[0],z1[1]),rows(B,z2[0],z2[1]); print('\nCONTROLS: zero (moves by), a known picking put in (true move; read), usual size of a cell'); 
    for n in r0: print('  %-44s zero %.2f | true %s | read %s'%(n,usual(rz[n],r0[n]),T(rt[n]-r0[n],'%+.1f'),T(rk[n]-r0[n],'%+.1f')))
    for nm,yr in (('2024',(2024,)),('2025',(2025,)),('2026',(2026,))):
        m=M[M.yr.isin(yr)].reset_index(drop=True); q=tree(m).predict_proba(X[F].values); w=np.clip((1-q[:,0])/po,.05,20); fw=np.clip(q[:,2]/P[:,2],.05,20); rm,ro,rw,rf=rows(m,np.ones(len(m))),rows(X,one),rows(X,w),rows(X,w,fw)
        t=X.c.values>0; print('\n####',nm,'weights of touched balls 5 50 95',T(np.quantile(w[t],[.05,.5,.95]),'%.2f'),'| of fair',T(np.quantile(fw[X.c.values==2],[.05,.5,.95]),'%.2f'),'| row: MLB | ours less | with MLB\'s touching less | and MLB\'s fair less | usual miss, was touch fair')
        for n in rm: print('  %-44s %s | %s | %s | %s | %.2f %.2f %.2f'%(n,T(rm[n],'%.1f'),T(ro[n]-rm[n],'%+.1f'),T(rw[n]-rm[n],'%+.1f'),T(rf[n]-rm[n],'%+.1f'),usual(ro[n],rm[n]),usual(rw[n],rm[n]),usual(rf[n],rm[n])),flush=True)
        s0,s1,s2=shape(X,one,yr),shape(X,w,yr),shape(X,fw,yr); print('  hard low balls, wrong 5 degrees of 1,000: right %.0f, touching %.0f, fair %.0f | left %.0f, %.0f, %.0f'%(s0['R'][0],s1['R'][0],s2['R'][0],s0['L'][0],s1['L'][0],s2['L'][0]))
