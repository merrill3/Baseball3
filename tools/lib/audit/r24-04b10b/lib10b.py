# 4b10b's shared parts: the axis of arm angle + 15, MLB's mean places (his own level and the count's step fitted together), the nine boxes.
import sys,os,json; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24-04b10a')); from base10a import *
CS=(0,1,2,10,11,12,20,21,22,30,31,32); K=['y','pitcher','t','same']; MID=2.5
def armfill(D):
    if D.arm_angle.isna().any(): D=D.assign(arm_angle=D.arm_angle.fillna(D.groupby(['y','pitcher'],observed=True).arm_angle.transform('mean'))); D=D.assign(arm_angle=D.arm_angle.fillna(D.arm_angle.mean()))
    return D
def uv(D,ax=15):
    "along and across on the axis of arm angle + ax"
    th=np.radians(D.arm_angle.values+ax); c,s=np.cos(th),np.sin(th); return D.ea.values*c+D.ez.values*s,D.ez.values*c-D.ea.values*s
def fast(D):
    D=D.reset_index(drop=True); D['t']=D.t.astype(str); D['y']=D.y.astype(str); return D
def centers(D,it=25):
    "{t: [same, other]: [[side x 12],[height x 12]]}: pitcher's level + count's step, alternating; the level's mean over the pitches of the cell's type and side"
    out={}
    for t in T:
        out[t]=[]
        for s in (True,False):
            q=D[(D.t==t)&(D.same==s)]; p=pd.factorize(q.y.astype(str)+'|'+q.pitcher.astype(str))[0]; ci=q.c.map({c:i for i,c in enumerate(CS)}).values; n=np.bincount(p); nc=np.bincount(ci,minlength=12); r=[]
            for v in (q.a.values,q.z.values):
                e=np.zeros(12)
                for _ in range(it): L=np.bincount(p,v-e[ci])/n; e=np.bincount(ci,v-L[p],minlength=12)/np.maximum(nc,1)
                r.append([round(float(x),3) for x in e+L[p].mean()])
            out[t].append(r)
    return out
def boxes(D): K=(D.a>.83,D.a.abs()<=.83,D.a<-.83); return np.array([100*(h&k).mean() for h in (D.z>3.4,D.z.between(1.6,3.4),D.z<1.6) for k in K])
def misfit(D,M): return sum(np.abs(boxes(D[(D.t==t)&((D.c%10==2)==k)])-boxes(M[(M.t==t)&((M.c%10==2)==k)])).sum()/16 for t in T for k in (0,1))
inz=lambda D:(D.a.abs()<=.83)&D.z.between(1.6,3.4)
GRP=lambda c:np.select([c.isin([2,12,22]),c.isin([20,30,31,32])],[2,1],0)   # count groups: 2 two strikes, 1 behind and 3-2, 0 else (placeOf's k)
def wholes(D):
    "{t: [along x 12 counts, across x 12]}, within one pitcher, count and side: the type's x one factor a count (all types together)"
    R=resid(D); u,v=uv(R); R=R.assign(u=u*u,v=v*v); a=R.groupby('t')[['u','v']].transform('mean'); f=(R[['u','v']]/a).groupby(R.c).mean()**.5; b=R.groupby('t')[['u','v']].mean()**.5
    return {t:[[round(float(b.loc[t,x]*f.loc[c,x]),3) for c in CS] for x in 'uv'] for t in T}
