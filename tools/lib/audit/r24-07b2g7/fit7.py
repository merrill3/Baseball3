# 7b2g7 part 3: link 1 with each swing's own hang in our replay (rule from hang.py), how far under by hang sized on the fifths only, then the turn table; and the ceiling.   from fit7 import *
import os,sys; ME7=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[ME7,ME7+'/../r24-07b2g6']; AR7=list(sys.argv); sys.argv=['x']
HOME7=ME7; from mech import *; ME7=HOME7
KR={0:0.,1:-.82,2:-1.27,3:-2.47,4:-2.47,5:-3.28,6:-2.36,7:-2.36}
def expect(z,ins,t): z=np.clip(z-2.25,-1.6,2.2); return -6.42*z-1.14*z*z+3.82*ins+np.vectorize(KR.get)(t)
def our7(n=300000,s=1,a='g8',s0=70):   # g8's swings, each with its own hang: hitter 3.9, place, kind, tie to depth and climb, chance 2.97
    X=ours6(a,s0=s0); bend(X); x,D=ready1(X,n,s); r=np.random.default_rng(s+40); ids,ix=np.unique(np.column_stack([x.yr,x.batter]),axis=0,return_inverse=True); own=r.normal(0,3.9,len(ids))[ix.ravel()]
    g=[x.yr,x.batter]; e=expect(x.z.values,x.ins.values,x.t.values); dv=lambda c:(x[c]-x.groupby(['yr','batter'])[c].transform('mean')).values
    x['dh']=own+r.normal(0,2.97,len(x))-.083*dv('climb')*.8-.153*dv('front0')*.8; x['h0']=e; m=(e+x.dh).mean(); x['h']=np.clip(32.3+(e+x.dh-m),3,70); x['hm']=x.h+0.; x['down']=-x.vaa; x['bat1']=x.bat0; return x,D
W7=dict(W0,mid=.0455,sp=.994,rise=-.1009,fall=0.,hg=0.,hs=0.,hc=1.,bk=.714,rx=0.); H7=dict(H0,hg=.005,hs=.005,hc=.05,rx=.1)
def turn7(x,D,W):
    m0=dict(W0); o=x.m.values
    WW=dict(W,mid=0.); vv=x.dh.values*W['hg']; x2=x.assign(m=o-W['mid']-vv,s=x.s.values*np.exp(W['hs']*x.dh.values/10*10)); xx=np.clip(-off1(x2,D,WW)/HR,-.9995,.9995); la,di,sp=hit3(xx,.915*x.v.values,x.bat0.values,x.down.values,x.climb.values,x.ad0.values,np.clip(W['hc']*x.h.values,3,75),x.R.values,x.vz.values,W['bk']); return la+D['rd']-x.aa.values,xx,di,sp,la
def fifth(d,h): c=np.digitize(d.ad,AB)*4+np.digitize(d.z,ZB6); e=h-pd.Series(h).groupby(c).transform('median').values; return np.digitize(e,np.quantile(e,[.2,.4,.6,.8]))
def histf(u,f,w): h=np.zeros((5,17)); np.add.at(h,(f,np.digitize(u,UE)),w); return h
def mk7(v,WD,W=None): W=dict(W or W7); W.update({w:float(q) for w,q in zip(WD,v)}); return W
def fit(F,WD,W): v=np.array([W[w] for w in WD]); v,f=gn(F,v,np.array([H7[w] for w in WD])); return mk7(v,WD,W),(f**2).sum()
