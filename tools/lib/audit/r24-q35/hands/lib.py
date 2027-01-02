import numpy as np,pandas as pd
CUT=[17.8,24.0,28.4,32.9,39.6]
def T(a,f='%+.1f'): return ' '.join(f%x for x in a)
def load():
    a=pd.read_pickle('slim.pkl'); a=a[~a.bunt&~a.high&a.hc].copy()
    need=['ad','aa','bs','ins','la','ev','dep','mph']; a['trk']=a[need].notna().all(axis=1)
    d=a[a.trk].copy(); d['u']=d.la-d.aa; d['turn']=-d.u; d['lost']=(1-d.ev/(1.23*d.bs+.2116*d.mph)).clip(0,.7); d['h']=100.*(d.ev>=95); d['b']=np.digitize(d.dep,CUT)
    return a,d.reset_index(drop=True)
def cells(q,turn=True,extra=()):
    k=[np.round(q.bs/3),np.round(q.mph/4)]+([np.round(q.u/5)] if turn else [])+list(extra); return pd.factorize(pd.MultiIndex.from_arrays(k))[0]
def dm(v,fes,it=25):
    v=np.asarray(v,float).copy()
    if v.ndim==1: v=v[:,None]
    df=pd.DataFrame(v)
    for i in range(1 if len(fes)==1 else it):
        for k in fes: df=df-df.groupby(k).transform('mean')
    return df.values
def fit(X,y,fes,who):
    Z=dm(np.column_stack([X,y]),fes); X=Z[:,:-1]; y=Z[:,-1]; A=np.linalg.pinv(X.T@X); b=A@X.T@y; e=y-X@b
    S=pd.DataFrame(X*e[:,None]).groupby(np.asarray(who)).sum().values; V=A@(S.T@S)@A; return b,np.sqrt(np.diag(V))
def bands6(q,y='h',turn=True,extra=(),morefe=()):
    X=np.column_stack([(q.b==j)*1. for j in (0,1,2,4,5)]); b,s=fit(X,q[y].values,[cells(q,turn,extra)]+list(morefe),q.who.values); return np.insert(b,3,0),np.insert(s,3,0)
def b23(q,y='h',turn=True,extra=(),morefe=(),addX=None):
    X=[(q.b==0)*1.,q.b.isin([1,2])*1.,(q.b==4)*1.,(q.b==5)*1.]
    if addX is not None: X+=list(addX)
    b,s=fit(np.column_stack(X),q[y].values,[cells(q,turn,extra)]+list(morefe),q.who.values); return b,s
def low(d): return d[d.la<10]
def mid(d): return d[(d.la>=10)&(d.la<25)]
