import pandas as pd, numpy as np
def dm(a,g): # demean by group
    a=np.asarray(a,float); s=pd.DataFrame(a).groupby(np.asarray(g)).transform('mean').values; return a-s.reshape(a.shape)
def fe(y,X,unit,cl): # within-unit OLS, errors clustered by batter
    X=np.column_stack(X) if isinstance(X,(list,tuple)) else np.asarray(X,float).reshape(len(y),-1)
    Xd=dm(X,unit); yd=dm(y,unit).ravel(); XtX=np.linalg.pinv(Xd.T@Xd); b=XtX@(Xd.T@yd); u=yd-Xd@b
    S=pd.DataFrame(Xd*u[:,None]).groupby(np.asarray(cl)).sum().values; V=XtX@(S.T@S)@XtX; return b,np.sqrt(np.diag(V))
def ols(y,X,cl):
    X=np.column_stack([np.ones(len(y))]+list(X)); XtX=np.linalg.pinv(X.T@X); b=XtX@(X.T@y); u=y-X@b
    S=pd.DataFrame(X*u[:,None]).groupby(np.asarray(cl)).sum().values; V=XtX@(S.T@S)@XtX; return b[1:],np.sqrt(np.diag(V))[1:]
