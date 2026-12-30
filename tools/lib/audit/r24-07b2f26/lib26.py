# 7b2f26 (695): shared. 693's fair ruler (ours on MLB's mix, box weights) and 694's by-the-bat ruler, ours joined to rec26.js's rows; the paper's reweighting; the relay's seconds. Counts only.
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24-07b2f24')); from lib24 import *; from scipy.optimize import brentq,minimize,least_squares
P4=(3,4,5,6); nm=dict(N4); OLD=dict(at={p:.1098 for p in P4},ev=.327,err=.311)
box=lambda z:(np.digitize(z.ev,[70,75,80,85,90,95,100,105])*4+np.digitize(z.la,[-5,1.5,6.5]))*4+z.L*2+held(z.bases)+144*((z.near-3)*6+np.digitize(z.f,[3,6,10,15,20]))
EB=[50,60,70,75,80,85,90,95,100,105]; LB=[-50,-40,-30,-20,-10,-5,0,5]; bat=lambda d:pd.Series(np.digitize(d.ev,EB)*10+np.digitize(d.la,LB),index=d.index)
def mix(a,b,f): A,B=f(a).value_counts(normalize=True),f(b).value_counts(normalize=True); return f(b).map(A/B).fillna(0).values
def mlb26():
    p=W+'m26.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    m=placed(mlb()); m['f'],m['near']=aside(m,spots(m,True)); m['end']=np.where(m.of&(m.man<7),8,m.man); m['turn']=m.e.isin(['grounded_into_double_play','double_play']); m.to_pickle(p); return m
MC='ev_ la_ who_ code_ b_ n_ x_ hd drop lost el back prel T0 up car ready td cov2 tball rel fly cov1 t1b tb late turnlen r0 xfer ran lost2 ch'.split()
def ours26(arm,m):
    p=W+'o26-%s.pkl'%arm
    if os.path.exists(p): return pd.read_pickle(p)
    o=ours(arm); o=o[o.la<9.5].reset_index(drop=True); a=np.concatenate([np.fromfile(W+'s26/%s-%d.f32.m'%(arm,s),'f4').reshape(-1,34) for s in SE]).astype(float)[:,:32]
    assert len(a)==len(o) and (np.abs(a[:,0]-o.ev)<1e-4).all(),'rows differ'; o=o.join(pd.DataFrame(a,columns=MC)); o['f'],o['near']=aside(o,spots(o,False)); o['end']=o.man; o['wf']=mix(m,o,box); o['wb']=mix(m,o,bat); o.to_pickle(p); return o
def paper(o,L=None):   # a weight for the misplay's new chance, and each row's chance of a hit and of an error
    w=np.ones(len(o)); h=o.hit.values*1.; e=o.err.values*1.
    if L is None: return w,h,e
    q=o.man.between(3,6).values&(o.hd>0).values&(o['drop']==0).values; X=np.exp((o.ev.values-90)/10); c=lambda A:np.minimum(.9,o.man.map(A['at']).fillna(0).values*X**A['ev']*o.hd.values)
    a,b=c(OLD),c(L); l=o.lost.values>0; w[q&l]=(b/np.maximum(a,1e-9))[q&l]; w[q&~l]=((1-b)/(1-a))[q&~l]
    z=o.man.between(3,6).values&(o.el.values==1); h[z]=1-L['err']; e[z]=L['err']; return w,h,e
def se(p,n,v): return max(np.sqrt(max(p*(1-p),1e-4)/max(n,1)),np.std(v,ddof=1)/np.sqrt(len(v)))
def rM(m,q,x): a=m[q]; v=[x(a[a.y==y]).mean() for y in Y]; p=x(a).mean(); return 100*p,100*se(p,len(a),v),[100*z for z in v]
def rO(o,q,x,w): W_=w[q]; X=x[q]; y=o.y.values[q]; v=[(W_*X)[y==s].sum()/W_[y==s].sum() for s in SE]; p=(W_*X).sum()/W_.sum(); return 100*p,100*se(p,W_.sum()**2/(W_**2).sum(),v),[100*z for z in v]
HE=lambda d:(d.hit|d.err)*1.; ER=lambda d:d.err*1.; HI=lambda d:d.hit*1.
p_=lambda x:np.where(x>-.25,1/(1+np.exp(-np.clip(x,-9,9)/.07)),0)
def relM(m): z=m[(m.bases==1)&(m.outs<2)&m.man.between(3,6)&~m.of&(m.turn|(m.e=='force_out'))&m.h2f.notna()].copy(); z['t']=z.h2f; return z
def relO(o,w=None): k=((o.bases==1)&(o.outs<2)&o.man.between(3,6)&o.code.isin([5,6])&(o.tball>0)&(o.ch==2)).values; z=o[k].copy(); z['w']=1. if w is None else w[k]; z['t']=z.tb-z.late; z['turn']=z.code==5; return z
def t1new(z,f): return np.maximum(z.tball+np.maximum(.2,z.turnlen-.717-.0091*np.maximum(0,z.td-40)+f(z))+z.fly,z.cov1)
def shift(a,b,t1=None):   # 693's B: seconds off our arrival that give MLB's turned on MLB's batters
    e=np.r_[0,np.arange(4.15,4.8,.1),99]; A=np.histogram(a.t,e)[0]/len(a); i=np.digitize(b.t,e)-1; B=np.bincount(i,weights=b.w,minlength=len(A)); w=b.w.values*(A/np.maximum(B,1e-9))[i]; q=(b.tb-(b.t1b if t1 is None else t1)).values; return brentq(lambda d:np.average(p_(q+d),weights=w)-a.turn.mean(),-1,2)
