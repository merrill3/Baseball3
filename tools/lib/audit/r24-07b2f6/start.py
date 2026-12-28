# 7b2f6d (579): where he really starts, the 15 ft cells taken out: (1) by variances, ours through the same cells saying how much they add; (2) one round hump put through the cells and fitted to their counts (ours as the control); how few cells hold MLB's starts; the roles; and against left-handers whether he goes with the batter's pull. (3) hits at 98 mph up that the fielder table lacks, by direction, the search file blurred as the table is.   python3 -W ignore start.py ARM-3 [YEARS=2026]
from lib66 import *; from scipy.stats import norm; from scipy.optimize import minimize; from own import oursown
a=pd.read_pickle('/root/w/oaa.pkl'); a=a[a.y.isin(YR)&(a.way!='Back')&a.sx.notna()]; o=oursown(ARM[0]); S6=np.linspace(-7.5,7.5,13)[:-1]+.625
pol=lambda X,Y:(np.degrees(np.arctan2(X,Y)),np.hypot(X,Y)); sp=lambda v:np.ptp(np.percentile(v,[10,90]))
def fit(X,Y):   # sd of degrees and of depth (at least .3 and 1), means; the cells' counts by a grid of points inside each
    u,c=np.unique(np.c_[X,Y],axis=0,return_counts=True); gx=u[:,0][:,None,None]+S6[None,:,None]; gy=u[:,1][:,None,None]+S6[None,None,:]; D_,H=pol(gx,gy); J=1/(H*np.pi/180)
    def L(q): s,t=.3+abs(q[1]),1+abs(q[3]); f=(norm.pdf((D_-q[0])/s)/s*norm.pdf((H-q[2])/t)/t*J).mean((1,2))*225; return -np.sum(c*np.log(.97*f+.03/60))   # 3 of 100 anywhere
    d,h=pol(X,Y); r=min((minimize(L,[d.mean()+e,s0,h.mean(),t0],method='Nelder-Mead',options=dict(maxiter=3000)) for e in (-1,1) for s0,t0 in ((2.5,8),(1.,4))),key=lambda r:r.fun); return r.x[0],.3+abs(r.x[1]),r.x[2],1+abs(r.x[3])
if __name__=='__main__':
    print(YR)
    for p in (5,6,4):
        for R in 'RL':
            x=a[(a.pos==p)&(a.side==R)]; g=o[(o.pos==p)&(o.R==(R=='R'))]; X,Y=x.sx.values+7.,x.sy.values-6.5; GXs,GYs=GX(g.sx_),GY(g.sy_); d,h=pol(X,Y); d1,h1=pol(GXs,GYs); add=(d1.var()-g.ds.var(),h1.var()-g.deep.var()); t=lambda v,q:max(v-q,0)**.5
            top=lambda X,Y:np.sort(np.unique(np.c_[X,Y],axis=0,return_counts=True)[1])[::-1][:4]*100./len(X); fm,fo=fit(X,Y),fit(GXs,GYs)
            print(' %s v %s n %d: middle of the cells degrees MLB %.1f ours %.1f (exactly %.1f), depth %.0f, %.0f | sd in degrees: MLB, cells taken out %.1f; ours %.1f | sd in depth %.1f; ours %.1f | hump through the cells: MLB %.1f (sd %.1f), %.0f ft (%.1f); ours %.1f (%.1f), %.0f (%.1f) | the four fullest cells hold: MLB %s; ours %s'%(PN[p],R,len(x),d.mean(),d1.mean(),g.ds.mean(),h.mean(),h1.mean(),t(d.var(),add[0]),g.ds.std(),t(h.var(),add[1]),g.deep.std(),*fm,*fo,f5(top(X,Y),'%.0f'),f5(top(GXs,GYs),'%.0f')))
            v=pd.Series(d,index=x.id.values); gr=v.groupby(level=0); k=gr.size()>=60; print('      men\'s own middles (60 plays up, %d men), sd %.1f degrees | roles of 100: %s'%(k.sum(),gr.mean()[k].std(),', '.join('%s %.0f (%.1f)'%(n.replace('Role of ',''),100*len(z)/len(x),pol(z.sx.values+7.,z.sy.values-6.5)[0].mean()) for n,z in x.groupby('role') if len(z)>=.02*len(x))))
    q=real(YR); q=q[(q.ev>=98)]; r=np.random.default_rng(4); jb=pd.read_pickle('/root/w/jback.pkl'); jb=jb[jb.y.isin(YR)&(jb.launch_speed>=98)&(jb.way!='Back')]; lin=lambda h:1-(jb[jb.hit==h].launch_angle>=10).mean(); bb=pd.read_pickle('/root/w/b.pkl'); bb=bb[bb.y.isin(YR)&(bb.la<10)&(bb.ev>=98)]; E=np.arange(-45,46,10)
    print(' hits, 98 mph up, of 100 in the search file that the fielder table has, by direction (from %s)'%' '.join('%d'%v for v in E[:-1]))
    for t,h in (('hits',1),('outs an infielder made',0)):
        s=q[(q.hit>0)] if h else q[q.out&q.pos.between(3,6)]; w=a[(a.ev>=98)&(a.hit==1)] if h else a[(a.ev>=98)&(a.out==1)]; dn=(bb.home_team!='COL').mean()
        dd=np.where(s.thru,135.,np.hypot(s.cx,s.cy) if 'cx' in s else 135.); dd=np.where(np.isfinite(dd),dd,125.); X=dd*np.sin(np.radians(s.q)); Y=dd*np.cos(np.radians(s.q)); f=lambda X,Y:np.histogram(pol(GX(X)+r.uniform(-7.5,7.5,len(X)),GY(Y)+r.uniform(-7.5,7.5,len(X)))[0],E)[0]
        A,B=f(X,Y),np.histogram(pol(w.sx*0+w.ix+7+r.uniform(-7.5,7.5,len(w)),w.iy-6.5+r.uniform(-7.5,7.5,len(w)))[0],E)[0]*dn*lin(h); print('   %-24s search %s = %d | table, Denver and liners taken off %s = %d | of 100 %s, all %.0f (error %.0f a step)'%(t,s4(A),A.sum(),s4(B),B.sum(),s4(100*B/A),100*B.sum()/A.sum(),100*(2/np.median(A))**.5))
