# 7b2g6 link 3: a fair ball's direction by where the bat points and the turn. Links 1's words frozen; the glance only as a weight (W2).   W1= W2=out/w2-G9L.json python -W ignore fit3.py NAME WORDS   (at, sd, kg, ka, sl: spread's growth with speed lost, au/ad_: middle's move with the turn)
from fit2 import *; U3=np.array([-30,-12,5,20,35,48]); P3=np.array([-35,-25,-15,-5,5,15,25,35]); HV.update(sl=.2,af=1.,ax=1.); V0.update(sl=0.,af=0.,ax=0.); GQ=(np.arange(24)+.5)/24; from scipy.special import ndtri
def smear(p,la,r):   # Savant's way: an infielder's ball on its 15 ft square; low balls taken as had 120 ft out (guess)
    x,y=120*np.sin(p*RAD),120*np.cos(p*RAD); G=lambda v:np.round(v/15)*15; q=np.degrees(np.arctan2(G(x)+r.uniform(-7.5,7.5,p.shape),G(y-.5)+.5+r.uniform(-7.5,7.5,p.shape))); return np.where(la<10,q,p)
def lost(x): return np.clip(1-x.sp.values/(1.23*x.bat0.values+.2116*x.v.values),0,.7)
def way3(x,V): return way(x,V)+V['af']*(x.front0.values-30)/10+V['ax']*x.ins.values
def spread(x,V): return V['sd']*(1+V['sl']*(lost(x)-.2))
def tab3(ad,u,p,w): k=(np.digitize(ad,AB)*7+np.digitize(u,U3))*9+np.digitize(p,P3); return np.bincount(k,w,441).reshape(49,9)
def res3(O,T1): n=T1.sum(1,keepdims=True); a=T1/np.maximum(n,1); b=O/np.maximum(O.sum(1,keepdims=True),1e-9); return ((b-a)/np.sqrt(a+.01)*np.sqrt(n/n.sum())*100).ravel()
def deal(x,V,g,n=3,s=3):
    r=np.random.default_rng(s); z=ndtri((np.arange(n)[:,None]+r.random((n,len(x))))/n); z=r.permuted(z,axis=0); p=bent(way3(x,V)+np.maximum(spread(x,V),1)*z,x.ln.values); back=np.abs(((x.di.values+180)%360)-180)>90; ok=(abs(p)<=45)&~back; return p,ok*(1-g)
def our3(x,V,g): p,w=deal(x,V,g); r=np.random.default_rng(9); q=smear(p,x.ln.values,r); n=len(p); return tab3(np.tile(x.ad.values,n),np.tile(x.u.values,n),q.ravel(),w.ravel())
def fair(q): q=q[(q.c==2)&q.land.notna()]; return q[abs(q.land)<=45]
if __name__=='__main__':
    NM,WD=ARG[1],[w for w in ARG[2].split(',') if w!='-']; x,D,W=ready2(); V1=dict(V0,**json.load(open(ME6+'/'+os.environ.get('W2','out/w2-G9L.json')))); V1.update(json.loads(os.environ.get('SET3','{}'))); g=pfoul(x,V1)[1]; E=fair(EVEN()); t=lambda q:tab3(q.ad.values,q.u.values,q.land.values,np.ones(len(q))); T0=t(E); mk=lambda v:dict(V1,**{w:float(q) for w,q in zip(WD,v)}); F=lambda v:res3(our3(x,mk(v),g),T0); v,h=np.array([V1[w] for w in WD]),np.array([HV[w] for w in WD]); f0=F(v); v,f=gn(F,v,h) if WD else (v,f0); V=mk(v); json.dump(V,open(ME6+'/out/w3-%s.json'%NM,'w'))
    q=fair(mlb6((2025,),'shared')); O=our3(x,V,g); print('## %s: start %.0f fit %.0f odd %.0f 2025 %.0f |'%(NM,(f0**2).sum(),(f**2).sum(),(res3(O,t(fair(pd.concat([mlb6((2024,),HOW,1),mlb6((2026,),HOW,1)]))))**2).sum(),(res3(O,t(q))**2).sum()),{w:round(V[w],3) for w in WD})
    if os.environ.get('SHOW'):
        gx=ours6('g8'); gx['u']=gx.la-gx.aa; gx=gx[(gx.r==3)&(abs(gx.land)<=45)]; r=np.random.default_rng(2); gx['land']=smear(gx.land.values,gx.la.values,r); print('   g8 as played, on the same table: fit %.0f, 2025 %.0f'%((res3(t(gx),T0)**2).sum(),(res3(t(gx),t(q))**2).sum()))
        p,w=deal(x,V,g); n=len(p); A_,U_,Pp,Ww,Ll=np.tile(x.ad.values,n),np.tile(x.u.values,n),p.ravel(),w.ravel(),np.tile(x.ln.values,n)
        for i in range(7):
            o=[]
            for j in range(7):
                a=(np.digitize(q.ad,AB)==i)&(np.digitize(q.u,U3)==j); b=(np.digitize(A_,AB)==i)&(np.digitize(U_,U3)==j); c=(np.digitize(gx.ad,AB)==i)&(np.digitize(gx.u,U3)==j)
                o.append('%s|%s|%s'%tuple(T(z,'%.0f') for z in (np.quantile(q.land[a],[.1,.5,.9]),wq(Pp[b],Ww[b],[.1,.5,.9]),np.quantile(gx.land[c],[.1,.5,.9]))) if a.sum()>150 and c.sum()>80 else '-')
            print('   ',['to -16','-8','-1','6','14','22','past'][i],' / '.join(o))
