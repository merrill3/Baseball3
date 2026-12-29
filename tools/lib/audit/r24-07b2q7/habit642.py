# 7b2q7 part 3: the sizes of the runner's rule, from MLB's plays alone: his chance of going by where the ball goes (a line between knots on the log-odds), the pitcher's ball apart, his sprint speed, and a habit of his own (normal, one a runner). Largest likelihood, 31-point sum over the habit. Writes /root/w/habit642.json.   python3 -I -W ignore habit642.py > out/habit.txt
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib642 import *
KI=[-40,-32.5,-26,-19,-11,-3,5,20,36]; KP=[-35,-11,0,11,20,35]   # knots, degrees (minus toward third)
def hat(x,K): x=np.clip(x,K[0],K[-1]); return np.array([np.interp(x,K,np.eye(len(K))[j]) for j in range(len(K))]).T
def design(q): h,p=hat(q.dir.values,KI),hat(q.dir.values,KP); P=q.P.values[:,None]; return np.c_[h*~P,p*P]
xg,wg=np.polynomial.hermite_e.hermegauss(31); wg=wg/wg.sum()
def fit(X,y,ids,s0=.6,own=True):
    n=ids.max()+1; th=np.r_[np.zeros(X.shape[1]),s0]; 
    def E(th):
        eta=(X@th[:-1])[:,None]+(abs(th[-1]) if own else 0)*xg[None]; p=1/(1+np.exp(-eta)); l=np.where(y[:,None]>0,np.log(np.clip(p,1e-12,1)),np.log(np.clip(1-p,1e-12,1))); L=np.zeros((n,31)); np.add.at(L,ids,l); m=L.max(1,keepdims=True); W=np.exp(L-m)*wg; t=W.sum(1); ll=(np.log(t)+m[:,0]).sum(); W/=t[:,None]
        r=(y[:,None]-p)*W[ids]; g=np.zeros((n,X.shape[1]+1)); np.add.at(g,ids,np.c_[X*r.sum(1)[:,None],(r@xg)[:,None]]); return ll,g
    lam=1e-3; ll,g=E(th)
    for _ in range(200):   # scoring with the runners' own outer products
        G=g.sum(0); 
        if not own: G[-1]=0
        I=g.T@g+1e-6*np.eye(len(th)); 
        for _ in range(12):
            st=np.linalg.solve(I+lam*np.diag(np.diag(I)),G); st=np.clip(st,-.7,.7); l2,g2=E(th+st)
            if l2>=ll-1e-10: break
            lam=max(lam*6,1e-6)
        else: break
        d=l2-ll; th,ll,g=th+st,l2,g2; lam=max(lam/6,1e-9)
        if d<1e-6: break
    I=g.T@g; e=np.sqrt(np.diag(np.linalg.pinv(I if own else I[:-1,:-1]))); return th,e,ll
def run(q,extra=None,own=True): v=(q.v.values-27.5); X=np.c_[design(q),v] if extra is None else np.c_[design(q),v,extra]; return fit(X,q.go.values,np.unique(q.who2,return_inverse=True)[1],own=own)
if __name__=='__main__':
    d=plays(); q=d[d.v.notna()].reset_index(drop=True); Y=(2024,2025,2026); th,e,ll=run(q); _,_,l0=run(q,own=False); nI,nP=len(KI),len(KP); sg=lambda x:1/(1+np.exp(-x))
    print('plays',len(q),'runners',q.who2.nunique(),'| log-likelihood with his own habit %.1f, with one habit for all %.1f'%(ll,l0)); yr={y:run(q[q.y==y].reset_index(drop=True)) for y in Y}
    def mar(c,s): return 100*(sg(c+s*xg)*wg).sum()
    print('of 100, a runner of 27.5 ft/s, over the habits; each year'); 
    for lab,K,o in (('infielders\' balls',KI,0),('the pitcher\'s',KP,nI)):
        print(' '+lab); 
        for j,k in enumerate(K): print('   %+5.1f deg: %5.1f | %s | log-odds %+.2f (%.2f)'%(k,mar(th[o+j],th[-1]),' '.join('%5.1f'%mar(yr[y][0][o+j],yr[y][0][-1]) for y in Y),th[o+j],e[o+j]))
    print('speed, log-odds a ft/s: %+.3f (%.3f); years %s'%(th[-2],e[-2],' '.join('%+.3f (%.3f)'%(yr[y][0][-2],yr[y][1][-2]) for y in Y))); print('his own habit, one sd, log-odds: %.3f (%.3f); years %s'%(abs(th[-1]),e[-1],' '.join('%.2f (%.2f)'%(abs(yr[y][0][-1]),yr[y][1][-1]) for y in Y)))
    B=pd.read_csv('/root/w/br2/xb.csv',encoding='utf-8-sig').rename(columns={'player_id':'who2','start_year':'y'}).groupby(['who2','y'])[['runner_runs_XB','N_runner_moved_XB']].sum().reset_index(); w=q.merge(B,on=['who2','y']); K=23; rho=.63; u=(w.runner_runs_XB/(w.N_runner_moved_XB+K)).values; v=w.v.values-27.5; u=u-np.polyval(np.polyfit(v,u,1),v); s1=u.std(); true=s1/rho**.5
    tb,eb,_=run(w,u/true); print('\nHis baserunning (Savant\'s extra-base runs a chance, his speed out, shrunk): log-odds one TRUE sd: %+.3f (%.3f) on %d plays; speed beside it %+.3f; his own habit left %.3f'%(tb[-2],eb[-2],len(w),tb[-3],abs(tb[-1])))
    for y in Y: m=(w.y==y).values; t,z,_=run(w[m].reset_index(drop=True),(u/true)[m]); print('   %d: %+.3f (%.3f)'%(y,t[-2],z[-2]))
    print('share of the variance between runners (log-odds) by his speed %.0f, baserunning %.0f, of 100'%tuple(100*x/(th[-1]**2+(th[-2]*q.v.std())**2) for x in ((th[-2]*q.v.std())**2,tb[-2]**2)))
    json.dump(dict(KI=KI,KP=KP,I=[round(x,3) for x in th[:nI]],P=[round(x,3) for x in th[nI:nI+nP]],v=round(th[-2],3),own=round(abs(th[-1]),3),br=round(tb[-2],3),brErr=round(eb[-2],3)),open('/root/w/habit642.json','w')); print(open('/root/w/habit642.json').read())
