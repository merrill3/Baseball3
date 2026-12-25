# Part 1 of 4b15e: does MLB's own miss (Savant's one-inch steps, over below 0) give MLB's launch of every ball hit, through the collision with MLB's own bats? One blur and one zero for all types.   SCR=.. python3 ruler15e.py [path]
#   A type's true miss: a bell (its own middle, its own spread) cut at 2.7 in; Savant reads it + zero + blur. Middle and spread are solved from Savant's steps, launch is then told, nothing fitted to it but blur and zero.  Needs 4b15c's offs.py (con.pkl).
import os,sys,json,numpy as np,pandas as pd; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-04b15c'); from coll import hit; from scipy.stats import norm; from scipy.optimize import minimize; from multiprocessing import Pool
S=os.environ['SCR']; T='FF SI FC SL ST CU CH FS'.split(); RIDE=[15.8,8,7.2,1.4,.2,-9.3,5.2,3]; R=2.7; K=np.arange(-4,5); LE=np.arange(-90,91,10); G=np.linspace(-R,R,541)
B=json.load(open(H+'/../r24arch/out/missz.json'))
def z(c,t): o=np.zeros(9); [o.__setitem__(r['bin']+4,o[r['bin']+4]+r['n']) for y in(2025,2026) for r in B[f'{y}|{c}|{t}']['z'] if abs(r['bin'])<=4]; return o
def dens(m,s): w=norm.pdf(G,m,s); return w/w.sum()
def bins(w,sg,c): e=np.arange(-4.5,5); F=norm.cdf((e[:,None]-G-c)/max(sg,.02))@w; h=np.diff(F); return h/h.sum()
def solve(h,sg,c,x0): return minimize(lambda v:((bins(dens(v[0],abs(v[1])+.05),sg,c)-h)**2).sum()*1e4,x0,method='Nelder-Mead',options=dict(maxiter=160,xatol=.003,fatol=1e-4))
def bats(d,i,n=30000):
    x=d[d.t==T[i]]; x=x.sample(n,replace=True,random_state=2); return x.release_speed.values*.915,x.bat_speed.values,-x.vaa.values,x.attack_angle.values
def out(D,b,i): th=np.arcsin(np.clip(D/R,-.9995,.9995)); L,e,_=hit(th,*b,1.25*RIDE[i],E0=.2242,ES=.00091,MU=.3); L=np.where((D<0)&(L>90),L-360,L); L=np.where((D>0)&(L<-90),L+360,L); return L,e
def fold(L): return np.where(abs(L)>90,np.sign(L)*(180-np.minimum(abs(L),180)),L)
def one(a):
    i,sg,c,h,b,tgt,x0=a; r=solve(h,sg,c,x0); m,s=r.x[0],abs(r.x[1])+.05; w=np.cumsum(dens(m,s)); D=np.interp((np.arange(len(b[0]))+.5)/len(b[0]),w,G); D=np.random.default_rng(3).permutation(D); L,e=out(D,b,i); g=np.histogram(fold(L),LE)[0]/len(L); return i,sg,c,m,s,r.fun,g,np.mean(abs(L)>90)
if __name__=='__main__':
    d=pd.read_pickle(S+'/m/con.pkl'); d=d[d.y>=2025]; tg=[]; bt=[]; hs=[]
    for i,t in enumerate(T): x=d[d.t==t]; w=np.where(x.fair,1,1.136); tg.append(np.histogram(x.launch_angle,LE,weights=w)[0]/w.sum()); bt.append(bats(d,i)); h=z(2,t)+z(4,t); hs.append(h/h.sum())
    N=np.array([(d.t==t).sum() for t in T]); N=N/N.sum(); J=[(i,sg,c,hs[i],bt[i],tg[i],[(hs[i]*K).sum()-c,1.3]) for sg in(0,.3,.5,.7,.9,1.1) for c in(-.6,-.4,-.2,0,.2,.4) for i in range(8)]
    with Pool(4) as P: Q=P.map(one,J,chunksize=8)
    print('blur, zero: gap to MLB\'s launch of every ball hit (points a 10-degree step, average over types) | misfit to Savant\'s steps, points'); best=None
    for k in range(0,len(Q),8):
        q=Q[k:k+8]; g=sum(N[i]*abs(q[i][6]-tg[i]).mean()*100 for i in range(8)); f=sum(N[i]*np.sqrt(q[i][5]/9) for i in range(8)); print('%.1f %+.1f  %.2f | %.2f'%(q[0][1],q[0][2],g,f)); best=min(best or (9,0),(g+f,k))
    q=Q[best[1]:best[1]+8]; print('best on both: blur %.1f zero %+.1f'%(q[0][1],q[0][2])); print('launch from',' '.join('%4d'%x for x in LE[:-1]))
    for i,t in enumerate(T): print('%s middle %.2f spread %.2f back %.3f'%(t,*q[i][3:5],q[i][7])); print('   MLB     ',' '.join('%4.1f'%x for x in 100*tg[i])); print('   told    ',' '.join('%4.1f'%x for x in 100*q[i][6]))
    a=sum(N[i]*tg[i] for i in range(8)); b=sum(N[i]*q[i][6] for i in range(8)); print('all MLB     ',' '.join('%4.1f'%x for x in 100*a)); print('all told    ',' '.join('%4.1f'%x for x in 100*b))
