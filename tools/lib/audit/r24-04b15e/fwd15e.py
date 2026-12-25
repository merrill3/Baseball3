# Part 1, forward, all balls hit: Savant's steps -> a bell by type cut at the edge, square to the closing path (inv15e.py) -> the collision with MLB's own bats -> launch, beside MLB's. Fouls without a launch (12 %) can only add to MLB's side, so what counts is where MLB has MORE than told.   SCR=.. python3 fwd15e.py [RHO BLUR]
#   RHO: how far the miss goes with the bat's own rise (a steeper bat passes over the ball), read from the balls themselves.
from ruler15e import *; from inv15e import *
def close(vb,va,g,p): g,p=np.radians(g),np.radians(p); return np.arctan2(vb*np.sin(g)+va*np.sin(p),vb*np.cos(g)+va*np.cos(p))
def launch(b,bt,i,mu=.3): q=close(*bt); th=np.arcsin(np.clip(b/R,-.9995,.9995))+q; L,e,_=hit(th,*bt,1.25*RIDE[i],E0=.2242,ES=.00091,MU=mu); L=np.where((b<0)&(L>90),L-360,L); return np.where((b>0)&(L<-90),L+360,L),e
def tell(i,h,bt,rho,sg):
    r=solve(h,sg,0,[(h*K).sum(),1.4]); m,s=r.x[0],abs(r.x[1])+.05; w=np.cumsum(dens(m,s)); g=np.random.default_rng(3); n=len(bt[0]); a=bt[3].argsort().argsort()/n; za=norm.ppf(np.clip(a,1e-4,1-1e-4)); u=norm.cdf(rho*za+np.sqrt(1-rho*rho)*g.standard_normal(n)); L,e=launch(np.interp(u,w,G),bt,i); return m,s,np.sqrt(r.fun/9),L,e
def main():
    d=pd.read_pickle(S+'/m/con.pkl'); d=d[d.y>=2025]; o=pd.read_pickle(S+'/m/sw.pkl'); o=o[(o.y>=2025)&(o.whiff!=1)]; miss=[1-o[(o.t==t)].launch_angle.notna().mean() for t in T]; c=d[d.fair]; q=np.arcsin(c.D/R)-close(c.release_speed*.915,c.bat_speed,-c.vaa,c.attack_angle); print('miss with the bat\'s rise, fair balls, by type:',' '.join('%.2f'%np.corrcoef(q[c.t==t],c.attack_angle[c.t==t])[0,1] for t in T)); f=~d.fair; u=np.arcsin(d.D/R)-close(d.release_speed*.915,d.bat_speed,-d.vaa,d.attack_angle); print('   every ball hit:',' '.join('%.2f'%u[d.t==t].corr(d.attack_angle[d.t==t],method='spearman') for t in T)); print('hit balls with no launch, % by type',np.round(100*np.array(miss),1))
    bt=[bats(d,i) for i in range(8)]; tg=[(1-miss[i])*np.histogram(d.launch_angle[d.t==t],LE)[0]/(d.t==t).sum() for i,t in enumerate(T)]; hs=[(lambda h:h/h.sum())(z(2,t)+z(4,t)) for t in T]; N=np.array([(d.t==t).sum() for t in T]); N=N/N.sum()
    for rho in(0,-.15,-.3,-.45,-.6):
        for sg in(0,.2,.4,.6):
            R_=[tell(i,hs[i],bt[i],rho,sg) for i in range(8)]; g=[np.histogram(fold(r[3]),LE)[0]/len(r[3]) for r in R_]; print('rho %+.2f blur %.1f | MLB over told, points, all types: %.1f; by type %s | Savant misfit %.2f'%(rho,sg,sum(N[i]*np.maximum(0,tg[i]-g[i]).sum()*100 for i in range(8)),' '.join('%.1f'%(100*np.maximum(0,tg[i]-g[i]).sum()) for i in range(8)),sum(N[i]*R_[i][2] for i in range(8))))
    rho,sg=(float(sys.argv[1]),float(sys.argv[2])) if len(sys.argv)>2 else (-.3,.2); R_=[tell(i,hs[i],bt[i],rho,sg) for i in range(8)]; print('at rho %.2f, blur %.1f. launch from'%(rho,sg),' '.join('%4d'%x for x in LE[:-1]))
    P=lambda n,x:print('%-26s'%n,' '.join('%4.1f'%v for v in 100*x)); gg=[np.histogram(fold(r[3]),LE)[0]/len(r[3]) for r in R_]
    for i,t in enumerate(T): print('%s true middle %.2f spread %.2f; gone back %.1f %%'%(t,*R_[i][:2],100*np.mean(abs(R_[i][3])>90))); P('   MLB, of all hit',tg[i]); P('   told',gg[i])
    P('all MLB',sum(N[i]*tg[i] for i in range(8))); P('all told',sum(N[i]*gg[i] for i in range(8)))
if __name__=='__main__': main()
