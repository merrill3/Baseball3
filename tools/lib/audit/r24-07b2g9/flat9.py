# 7b2g9 part 7: a barrel flatter than its plane, asked twice: by fair balls' direction (lead refitted at each flatness) and by the balls out of reach (the tracker's errors' own share beside).   python -I -W ignore flat9.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from left9 import *; from dir9 import at,lead
FL=(-6,-3,0,3,6,9,12); LL=(0.,5.,10.,15.,20.,25.)
def one(a): q,f,L,h=a; return solve9(q,q.laj.values,flat=np.full(len(q),f+1e-9),lead=L,how=h)[0]
def at2(G,L): L=np.clip(L,LL[0],LL[-1]); i=np.clip((L//5).astype(int),0,len(LL)-2); w=(L-5*i)/5; r=np.arange(len(G)); return G[r,i]*(1-w)+G[r,i+1]*w
if __name__=='__main__':
    D=fair9(swings()); D=D[D.haa.abs()<12]; S=[D[D.yr==y].sample(9000,random_state=5).reset_index(drop=True) for y in Y]; T_=take()
    with Pool(4) as P:
        for n,h,w in (('square, a middle of ours','plane',None),('led a b c, in the plane','plane',LJ['plane|a b c, no middle']),('led a b c, round the vertical','up',LJ['up|a b c, no middle'])):
            Ls=(0.,) if w is None else LL; g=P.map(one,[(q,f,L,h) for q in S for f in FL for L in Ls]); o=[]; k=0
            for q in S:
                G=[np.column_stack(g[k+i*len(Ls):k+(i+1)*len(Ls)]) for i in range(len(FL))]; k+=len(FL)*len(Ls); ok=np.all([abs(x[:,0]-q.ad.values)<85 for x in G],0); v=q[ok].reset_index(drop=True); G=[x[ok] for x in G]
                o.append([fit9(v,(lambda p,x=x:p[0]+x[:,0]) if w is None else (lambda p,x=x:at2(x,lead(p,v))),[13.] if w is None else w)[1] for x in G])
            o=1000*(np.array(o)[:,2:3]-np.array(o)); best=[(lambda p:-p[1]/2/p[0])(np.polyfit(FL[1:6],x[1:6],2)) for x in o]; print('%-32s flatter by %s: direction\'s gain per 1,000 %s | best by year %s (%.1f)'%(n,FL,T(o.mean(0),'%+.0f'),T(best,'%+.1f'),se3(best)))
            kw=[dict(({} if w is None else dict(words=w,how=h)),**({'flat':float(f)} if f else {})) for f in (0,3,6,9,12)]; c=P.map(cant,[(q,q.la.values,k_) for k_ in kw for q in T_]); W_=P.map(world,[(q,k_,1,3) for k_ in kw for q in T_]); e=P.map(cant,[(q,q.la.values,k_) for k_,q in zip([x for x in kw for _ in Y],W_)]); m=lambda z:np.array([100*x.mean() for x in z]).reshape(5,3)
            print('        out of reach by 5 at 0 3 6 9 12 flatter: MLB %s | made by the tracker\'s errors %s'%(T(m(c).mean(1),'%.2f'),T(m(e).mean(1),'%.2f')))
