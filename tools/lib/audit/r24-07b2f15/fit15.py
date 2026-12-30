# 7b2f15 (677), part 2: the misplay's four numbers on paper: a drawn time laid on every ground ball a man of ARM's picked up (his margin at first and at the base chosen), against MLB's curve (hits and errors, hard and soft, not chops, first second third short, eight bins).
#   python3 -I -W ignore fit15.py ARM [at ev time err: read these only] [clock=.1: our clean clock slower by so much] [keep: after a misplay the infield still makes up BALL.adapt of the runner's time] [adapt=.35: another BALL.adapt on clean plays]     ARM is the arm without the misplay (shut)
import sys; sys.path.insert(0,'.'); exec(open('read15.py').read()); from scipy.optimize import minimize
A=sys.argv[1]; NUM=[float(x) for x in sys.argv[2:] if '=' not in x and x!='keep']; CK=float(([x[6:] for x in sys.argv if x.startswith('clock=')] or [0])[0]); KEEP='keep' in sys.argv; AD=float(([x[6:] for x in sys.argv if x.startswith('adapt=')] or [.7])[0])/.7
import re; SD=float(re.search(r'playSd: ([\d.]+)',open('/root/w/c15/js/core/tune.js').read())[1])
M=mlb(); M=prep(M[M.man.between(3,6)&M.h2f.notna()]); M=M[~M.chop]; o=ours(A); nl=len(o); t=prep(touch(o)); t=t[t.man.between(3,6)&~t.chop].copy()
ran=t.g==1; fum=(t.g==0)&(t.k==3); kn=(t.k==1); wild=ran&(t.k==3); play=ran&(t.k==2)   # play: a clean pickup, a throw or a carry; what the misplay replaces: fum, kn
hands=(fum.sum())/(.01536*(np.where(t.dive==1,2,1)*(ran|fum)).sum()); print('%s: balls %d; the fumble\'s chance over ERR.ground (the Hands\' mean) %.2f; playSd %.3f'%(A,len(t),hands,SD))
slack=np.where(t.carry==1,0,np.maximum(0,(t['cov']-(t.up+t.ran+t.xfer-t.hurry+t.tht)).values)); mg=np.maximum(np.where(t.base==1,-99,t.margin),(t.tb-t.t1).values).astype(float)-CK; cg=(t.tb-t.t1).values-CK
hu=np.where(t.carry==1,0,t.hurry); mg=np.where((t.base==1).values|(t.margin.values<=cg+CK),mg-hu*(1-AD),mg); cg=cg-hu*(1-AD); ml=mg if KEEP else np.maximum(np.where(t.base==1,-99,t.margin-CK),cg-hu*AD)   # ml: the margin a misplay eats into: no hurry for the runner in it
Q=(np.arange(48)+.5)/48; EXP=-np.log(1-Q)
P=t[play]; m1=mg[play.values]; c1=cg[play.values]; sl=slack[play.values]; m2=ml[play.values]; safe0=1/(1+np.exp(np.clip(m1/SD,-40,40)))
cellof=lambda d:(d.man.values-3)*16+np.where(d.hard,0,8)+d.b.values; NC=64
cp=cellof(P); w=t.w.values; ct=cellof(t); n=np.bincount(ct,w,NC); fixed=np.bincount(ct,w*(t.s&~play&~fum&~kn).values,NC); lostn=np.bincount(ct,w*(fum|kn).values,NC); np_=np.bincount(cp,minlength=NC); scale=(np_+lostn)/np.maximum(np_,1)   # the balls the old fumble and knock-down took are given back as clean plays of the same cell
def paper(at,ev,tm,err):
    p=np.minimum(.9,at*np.exp(ev*(P.ev.values-90)/10)*hands*np.where(P.dive==1,2,1)); d=np.maximum(0,tm*EXP[None,:]-sl[:,None]); s=(1/(1+np.exp(np.clip((m2[:,None]-d)/SD,-40,40)))).mean(1)
    both=fixed+scale*np.bincount(cp,(1-p)*safe0+p*s,NC); e=err*scale*np.bincount(cp,p*s*(c1>0),NC)+np.bincount(ct,w*(wild&t.err).values,NC); return 100*both/n,100*e/n,p
MC=np.array([cell(M[(M.man==3+c//16)&(M.hard==(c%16<8))&(M.b==c%8)],'s') for c in range(NC)]); ME=cell(M,'err')
sE=100*np.sqrt(np.maximum(.05*.95,0)/np.maximum(n,1)); W=1/(MC[:,1]**2+sE**2)
def loss(x): b,_,_=paper(np.exp(x[0]),x[1],np.exp(x[2]),.4); return (W*(b-MC[:,0])**2).sum()
def err_for(a,e,tm):
    f=lambda k:(paper(a,e,tm,k)[1]*n).sum()/n.sum(); z,o1=f(0),f(1); return (ME[0]-z)/(o1-z)
if NUM: X=NUM
else:
    best=min((minimize(loss,x0,method='Nelder-Mead',options=dict(xatol=.003,fatol=.05,maxiter=160)) for x0 in ([np.log(.2),.1,np.log(1.3)],[np.log(.12),0,np.log(.6)])),key=lambda r:r.fun); x=best.x; X=[np.exp(x[0]),x[1],np.exp(x[2])]; X.append(err_for(*X))
    J=[]; h=(.05,.03,.05)
    for i in range(3): y=x.copy(); y[i]+=h[i]; z=x.copy(); z[i]-=h[i]; J.append((paper(np.exp(y[0]),y[1],np.exp(y[2]),.4)[0]-paper(np.exp(z[0]),z[1],np.exp(z[2]),.4)[0])/(2*h[i]))
    J=np.array(J); C=np.linalg.inv((J*W)@J.T); s=np.sqrt(np.diag(C)); print('fitted: at %.4f (x/ e^%.2f) ev %.3f (%.3f) time %.3f (x/ e^%.2f) err %.3f; chance and time together %.2f'%(X[0],s[0],X[1],s[1],X[2],s[2],X[3],C[0,2]/s[0]/s[2]))
    for k in (.7,1.0,1.4,2.0,3.0): r=minimize(lambda y:loss([y[0],y[1],np.log(k)]),x[:2],method='Nelder-Mead',options=dict(maxiter=60,xatol=.01,fatol=.1)); print('  time held at %.1f: at %.3f ev %+.3f, misfit %.1f (best %.1f)'%(k,np.exp(r.x[0]),r.x[1],r.fun,best.fun))
b,e,p=paper(*X); print('at %.4f ev %.3f time %.3f err %.3f | clock %+.2f | misfit %.1f over 64 cells (without a misplay %.1f) | misplays of 100 balls picked up: hard %.1f soft %.1f; nobody out for them %.1f of 100 balls'%(*X,CK,(W*(b-MC[:,0])**2).sum(),(W*(paper(1e-9,0,1,0)[0]-MC[:,0])**2).sum(),100*p[P.hard].mean(),100*p[~P.hard].mean(),((b-paper(1e-9,0,1,0)[0])*n).sum()/n.sum()))
print('errors of 100: MLB %.2f (%.2f) paper %.2f'%(ME[0],ME[1],(e*n).sum()/n.sum())); 
if CK==0: 
    for g,nm in ((0,'first'),(1,'second'),(2,'third'),(3,'short')):
        for h in (0,1): k=np.arange(8)+16*g+8*h; print('  %-6s %s MLB %s | paper %s'%(nm,('hard','soft')[h],' '.join('%5.1f'%v for v in MC[k,0]),' '.join('%5.1f'%v for v in b[k])))
B=np.bincount; mid=np.bincount(t.b.values,w*t.h2f.values,8)/B(t.b.values,w,8); q=lambda v,nn,h,k:np.polyfit(mid,[(v[idx]*nn[idx]).sum()/nn[idx].sum() for idx in ([c for c in range(64) if c%8==i and (c%16<8)==h and (k is None or c//16==k)] for i in range(8))],1,w=np.sqrt([nn[[c for c in range(64) if c%8==i and (c%16<8)==h and (k is None or c//16==k)]].sum() for i in range(8)]))[0]
print('per second slower, hits and errors, a line through the eight bins: '+' | '.join('%s MLB %+.1f paper %+.1f'%(nm,q(MC[:,0],MC[:,2],h,k),q(b,n,h,k)) for nm,h,k in (('hard, all four',True,None),('soft',False,None),('hard first',True,0),('second',True,1),('third',True,2),('short',True,3))))
