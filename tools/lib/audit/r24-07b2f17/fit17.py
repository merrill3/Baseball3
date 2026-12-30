# 7b2f17 (681), part 2: the pitcher's own chance and time on paper: a drawn time laid on every ball he picked up in ARM (an arm where he never misplays one: t3z), against MLB's hits and errors of 100 on low balls he touches first, no chops, 16 cells (four time bins by four speeds).
#   python3 -I -W ignore fit17.py t3z t1c [at time: read these only]      (t1c: only for his Hands, how often he misplayed a ball there over the chance without them)
import sys,re,json; sys.argv,AV=[sys.argv[0]],sys.argv[1:]; exec(open('part1.py').read().split("if __name__")[0]); from scipy.optimize import minimize
SD=float(re.search(r'playSd: ([\d.]+)',open('/root/w/c17/js/core/tune.js').read())[1]); G=json.load(open('/root/w/arms/t1c.json'))['BALL.misplay']; EV,ER=G['ev'],G['err']; NUM=[float(x) for x in AV[2:]]
def mine(a):   # his balls from the 31 floats, those by his glove at 675's share
    o=ours(a); g=o.glove&o.hit; k=min(1,KNOCKED/(1000*g.sum()/len(o))); by=(o.past==0)&(o.man!=1); t=o[(o.man==1)|by].copy(); t['by']=by[t.index]; t['w']=np.where(t.by,k,1.0); t['s']=t.hit|t.err; t['chop']=t.la<-15.5; return t,len(o)
c,_=mine(AV[1]); p=(~c.by)&(c.g==1); hands=(c.lost>0)[p].sum()/np.minimum(.9,G['at']*np.exp(EV*(c.ev[p]-90)/10)).sum()
T0,nl=mine(AV[0]); M0=mlb17(); M0=M0[(M0.man==1)&(M0.la<10)&M0.h2f.notna()].copy(); M0['chop']=M0.la<-15; M0['s']=M0.hit|M0.err
print('his Hands on average %.2f; his balls %d of %d low balls; MLB %d'%(hands,len(T0),nl,len(M0)))
Q=(np.arange(48)+.5)/48; EXP=-np.log(1-Q); NC=16
def setup(ch):
    global t,P,m1,c1,sl,cp,ct,n,fixed,ferr,MC,W,ME,MM
    t=T0[ch|~T0.chop].copy(); MM=M0[ch|~M0.chop]; cel=lambda d:(np.digitize(d.ev,[75,85,95])*4+np.digitize(d.h2f,TB[1:-1])).astype(int); own=~t.by; play=(own&(t.g==1)&(t.k==2)).values; P=t[play]
    c1=(P.tb-P.t1).values; m1=np.maximum(np.where(P.base==1,-99,P.margin),c1); sl=np.where(P.carry==1,0,np.maximum(0,(P['cov']-(P.up+P.ran+P.xfer-P.hurry+P.tht)).values)); cp,ct=cel(P),cel(t); w=t.w.values
    n=np.bincount(ct,w,NC); fixed=np.bincount(ct,w*(t.s&~play),NC); ferr=np.bincount(ct,w*(t.err&~play),NC); km=cel(MM); MC=np.array([cell(MM[km==i],'s') for i in range(NC)]); ME=np.array([cell(MM[km==i],'err')[0] for i in range(NC)]); sE=100*np.sqrt(np.maximum(MC[:,0]/100*(1-MC[:,0]/100),1e-3)/n); W=1/(MC[:,1]**2+sE**2)
def paper(at,tm):
    q=np.minimum(.9,at*np.exp(EV*(P.ev.values-90)/10)*hands); d=np.maximum(0,tm*EXP[None,:]-sl[:,None]); s=(1/(1+np.exp(np.clip((m1[:,None]-d)/SD,-40,40)))).mean(1); s0=1/(1+np.exp(np.clip(m1/SD,-40,40)))
    return 100*(fixed+np.bincount(cp,(1-q)*s0+q*s,NC))/n,100*(ferr+ER*np.bincount(cp,q*s*(c1>0),NC))/n,q
def say(nm,X):
    b,e,q=paper(*X); hd=P.ev.values>=85; mid=np.array([np.average(t.h2f[(np.digitize(t.h2f,TB[1:-1])==i)]) for i in range(4)])
    def fall(v,nn,rows): y=[sum(v[r*4+i]*nn[r*4+i] for r in rows)/sum(nn[r*4+i] for r in rows) for i in range(4)]; return np.polyfit(mid,y,1,w=np.sqrt([sum(nn[r*4+i] for r in rows) for i in range(4)]))[0],(v.reshape(4,4)[rows]*nn.reshape(4,4)[rows]).sum()/nn.reshape(4,4)[rows].sum()
    print('%s: at %.3f time %.2f | misfit %.1f over 16 | his chance on a hard ball %.0f of 100, a soft one %.0f; of hard balls at the cap of .9: %.0f of 100'%(nm,*X,(W*(b-MC[:,0])**2).sum(),100*q[hd].mean(),100*q[~hd].mean(),100*(q>=.9)[hd].mean()))
    for r,(h,rows) in (('hard',(1,[2,3])),('soft',(0,[0,1]))): print('  %s: hits and errors, a second and the level: MLB %+.1f, %.1f | paper %+.1f, %.1f | errors MLB %.1f paper %.1f'%(r,*fall(MC[:,0],MC[:,2],rows),*fall(b,n,rows),fall(ME,MC[:,2],rows)[1],fall(e,n,rows)[1]))
    for r in range(4): print('  %-5s MLB %s | paper %s'%(('<75','75','85','95+')[r],' '.join('%5.1f(%.1f)'%tuple(MC[r*4+i,:2]) for i in range(4)),' '.join('%5.1f'%b[r*4+i] for i in range(4))))
def fit(sel=None):
    ww=W if sel is None else W*sel; f=lambda x:(ww*(paper(np.exp(x[0]),np.exp(x[1]))[0]-MC[:,0])**2).sum(); r=min((minimize(f,x0,method='Nelder-Mead',options=dict(xatol=.003,fatol=.02,maxiter=200)) for x0 in ([np.log(.5),np.log(2)],[np.log(.2),np.log(4)])),key=lambda r:r.fun); return np.exp(r.x),r.fun,f
if __name__=='__main__':
    for ch,nm in ((False,'no chops (the fit)'),(True,'chops in (beside)')):
        setup(ch); print('\n== '+nm)
        if NUM: say('read',NUM); continue
        say('today, never one',(1e-9,1)); say("the infielders'",(G['at'],G['time'])); X,q,f=fit(); say('FIT',X)
        if ch: continue
        for k in (1.33,2,3,4,6,9): r=minimize(lambda y:f([y[0],np.log(k)]),[np.log(X[0])],method='Nelder-Mead',options=dict(xatol=.01,fatol=.05,maxiter=60)); print('  time held at %.2f: at %.3f misfit %.1f'%(k,np.exp(r.x[0]),r.fun))
        J=np.array([(paper(*(X*np.exp(h)))[0]-paper(*(X*np.exp(-h)))[0])/.1 for h in (np.array([.05,0]),np.array([0,.05]))]); C=np.linalg.inv((J*W)@J.T); s=np.sqrt(np.diag(C)); print('  errors: at x/ %.2f, time x/ %.2f; together %.2f'%(*np.exp(s),C[0,1]/s[0]/s[1]))
        for nm2,m in (('hard only',np.arange(16)>=8),('soft only',np.arange(16)<8)): X2,q2,_=fit(m*1.); print('  %s: at %.3f time %.2f, misfit %.1f over 8'%(nm2,*X2,q2))
