# 7b2f16 (679), part 2: the misplay's numbers and BALL.adapt fitted together on paper: fit15.py's paper (from the arm without the misplay, shut) with adapt a free number, corrected cell by cell by what t1a (.7) and t1b (0) played less their own paper.   python3 -I -W ignore fit16.py
import sys,io,contextlib; sys.path.insert(0,'../r24-07b2f15'); sys.argv=['x','shut','.11','.328','1.325','.311']
with contextlib.redirect_stdout(io.StringIO()): exec(open('../r24-07b2f15/fit15.py').read().replace("open('read15.py')","open('../r24-07b2f15/read15.py')"))
import json
# everything below at any adapt: the clean margins without the hurry, and what one whole share of it adds
hu=np.where(t.carry==1,0,t.hurry); c0=(t.tb-t.t1).values-hu; o0=np.where(t.base==1,-99.,t.margin.values.astype(float)); viafirst=(t.base==1).values|(t.margin.values<=(t.tb-t.t1).values)   # t1 has the hurry in it (tune .7)
hu1=hu/.7; pl=play.values; c0,o0,h1=c0[pl],o0[pl],hu1[pl]; hd,ev_,dv=P.hard.values,P.ev.values,np.where(P.dive==1,2,1)
fw=np.bincount(ct,w*(wild&t.err).values,NC); np2=np_
def paper5(at,ev,tm,ad,err):
    p=np.minimum(.9,at*np.exp(ev*(ev_-90)/10)*hands*dv); cl=np.maximum(o0,c0+ad*h1); mis=np.maximum(o0,c0); d=np.maximum(0,tm*EXP[None,:]-sl[:,None]); s=(1/(1+np.exp(np.clip((mis[:,None]-d)/SD,-40,40)))).mean(1); s0=1/(1+np.exp(np.clip(cl/SD,-40,40)))
    both=fixed+scale*np.bincount(cp,(1-p)*s0+p*s,NC); e=err*scale*np.bincount(cp,p*s*(c0+ad*h1>0),NC)+fw; return 100*both/n,100*e/n
ARM={.7:'t1a',0.:'t1b'}; OFF={}; EO={}; VAR=np.zeros(NC)
for ad,a in ARM.items():
    L=json.load(open('/root/w/arms/%s.json'%a))['BALL.misplay']; pb,pe=paper5(L['at'],L['ev'],L['time'],ad,L['err']); d=prep(touch(ours(a))); d=d[d.man.between(3,6)&~d.chop]; k=cellof(d); nn=np.bincount(k,d.w,NC); y=100*np.bincount(k,d.w*d.s,NC)/nn; e=100*np.bincount(k,d.w*d.err,NC)/nn
    OFF[ad]=y-pb; EO[ad]=(e*nn).sum()/nn.sum()-(pe*n).sum()/n.sum(); v=1e4*np.maximum(y/100*(1-y/100),1e-4)/nn; VAR+=v/2
    print('%s played less its paper, hits and errors of 100, by man hard and soft: %s | errors %+.2f | chi2 %.0f over 64'%(a,' '.join('%+.2f'%((OFF[ad]*nn)[j:j+8].sum()/nn[j:j+8].sum()) for j in range(0,64,8)),EO[ad],(OFF[ad]**2/(v+sE**2)).sum()))
FIX=True; off=lambda ad:(OFF[0.]+(OFF[.7]-OFF[0.])*ad/.7) if FIX else 0; eoff=lambda ad:(EO[0.]+(EO[.7]-EO[0.])*ad/.7) if FIX else 0
def run(ad,x0,sel=None,free=False):
    W2=1/(MC[:,1]**2+sE**2+(VAR if FIX else 0)); 
    if sel is not None: W2=W2*sel
    f=lambda x:(W2*(paper5(np.exp(x[0]),x[1],np.exp(x[2]),x[3] if free else ad,.4)[0]+off(x[3] if free else ad)-MC[:,0])**2).sum()
    r=minimize(f,list(x0)+([ad] if free else []),method='Nelder-Mead',options=dict(xatol=.003,fatol=.03,maxiter=260)); return r.x,r.fun
def fall(v,s,h=None): 
    k=[[c for c in range(64) if c%8==i and s(c)] for i in range(8)]; return np.polyfit(mid,[(v[j]*n[j]).sum()/n[j].sum() for j in k],1,w=np.sqrt([n[j].sum() for j in k]))[0]
def prof(name,sel,G=(-.6,-.4,-.2,0,.1,.2,.35,.5,.7)):
    x=[np.log(.11),.33,np.log(1.3)]; R=[]
    for g in G: x1,q=run(g,x,sel); R.append((g,x1,q)); x=x1 
    g=np.array([r[0] for r in R]); q=np.array([r[2] for r in R]); c=np.polyfit(g,q,2); best=-c[1]/2/c[0]; dof=(64 if sel is None else int((sel>0).sum()))-4; mn=np.polyval(c,best); er=np.sqrt(max(mn/dof,1)/c[0]) if c[0]>0 else np.nan
    print('  %-22s misfit at adapt %s | a parabola: best %+.2f (%.2f), misfit there %.0f'%(name,' '.join('%+.2f:%.1f'%(a,b) for a,b in zip(g,q)),best,er,mn)); return R
CE=np.arange(64)
if __name__=='__main__':
    print('check, the old paper at adapt 0 and .7 (122.7, 144.9): %.1f %.1f'%tuple((W*(paper5(*z,.3)[0]-MC[:,0])**2).sum() for z in ((.11,.328,1.325,0),(.1469,.324,.979,.7))))
    from multiprocessing import Pool
    for FIX in (False,True):
        print('\n'+('corrected by what was played' if FIX else 'the paper alone')); R=prof('all 64 cells',None)
        r=[z for z in R if z[0]>=0]; z=min(r,key=lambda u:u[2]); ad,x,q=z
        if ad>0 or r[0][2]>r[1][2]: x5,q=run(ad,x,None,True); x,ad=x5[:3],min(.7,max(0,x5[3]))
        X=(np.exp(x[0]),x[1],np.exp(x[2]),ad); e0,e1=[(paper5(*X,k)[1]*n).sum()/n.sum()+eoff(ad) for k in (0,1)]; er=(ME[0]-e0)/(e1-e0); b=paper5(*X,er)[0]+off(ad)
        print('  THE FIT, adapt held to 0 to .7: at %.4f ev %.3f time %.3f err %.3f adapt %.3f | misfit %.1f'%(*X[:3],er,ad,q))
        for nm,s in (('hard, the four',lambda c:c%16<8),('soft, the four',lambda c:c%16>=8)): print('  %s, a second: MLB %+.1f | the fit %+.1f'%(nm,fall(MC[:,0],s),fall(b,s)))
        if FIX:
            prof('hard only',(CE%16<8)*1.); prof('soft only',(CE%16>=8)*1.)
            for g,nm in ((0,'first'),(1,'second'),(2,'third'),(3,'short')): prof(nm+' only',(CE//16==g)*1.)
