# 7b2f47 (716): shared. Errors by man on three counts, by speed, glove or throw; hits by the bat. Counts only, no play's words.
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24-07b2f38b')); from lib38b import *
PS=(3,4,5,6,1); NP={3:'first',4:'second',5:'third',6:'short',1:'pitcher'}; BD3=((0,75),(75,95),(95,250)); ALLB=(0,250)
def err1(p,n,v): return max(np.sqrt(max(p*(1-p),1e-6)/max(n,1)),np.std(v,ddof=1)/np.sqrt(len(v)))
def rate(k,n,y):   # of 100: value, error, seasons
    k=np.asarray(k,float); n=np.asarray(n,float); v=[k[y==s].sum()/n[y==s].sum() for s in np.unique(y)]; p=k.sum()/n.sum(); return 100*p,100*err1(p,n.sum(),v),[100*z for z in v]
def cntM(M,p,c):   # MLB's errors on his balls, a count each row
    a=((M.end==p)&M.err).values
    if c=='a': return a*1
    if c=='glove': return (a&(M.cls==2).values)*1
    if c=='throw': return (a&(M.cls==1).values)*1
    if c=='rest': return (a&~M.cls.isin([1,2]).values)*1
    return a*1+((M.ch==p)&M.kind.isin([1,2] if c=='b' else [1,2,3,4])).values*1
def cntO(o,p,c):
    a=((o.qm==p)&(o.qE==1)).values; g=(o.el==1).values
    if c=='a': return a*1
    if c=='glove': return (a&g)*1
    if c=='throw': return (a&~g)*1
    if c=='rest': return a*0
    return a*1+(o.qe==p).values*1
def band(d,b): return ((d.ev>=b[0])&(d.ev<b[1])).values
def row(M,O,p,c,b=ALLB,sm=None):
    sm=sm or (lambda d:np.ones(len(d),bool)); m=rate(cntM(M,p,c)*(band(M,b)&sm(M)),(M.end==p).values&band(M,b)&sm(M),M.y.values)
    return m,{a:rate(cntO(o,p,c)*(band(o,b)&sm(o)),(o.qm==p).values&band(o,b)&sm(o),o.y.values) for a,o in O.items()}
def show(t,m,R,yrs=False):
    s='%-24s MLB %.2f (%.2f)%s'%(t,m[0],m[1],' '+' '.join('%.2f'%z for z in m[2]) if yrs else '')
    for a,z in R.items(): e=np.hypot(m[1],z[1]); s+=' | %s %.2f (%.2f)%s%s'%(a,z[0],z[1],' '+' '.join('%.2f'%q for q in z[2]) if yrs else '','*%.1f'%((z[0]-m[0])/e) if abs(z[0]-m[0])>2*e else '')
    print(s)
def hits(M,o,f,w):   # of 1,000 low balls
    k=f(M).values*1.; m=rate(k,np.ones(len(M)),M.y.values); W_=o[w].values; z=rate(f(o).values*W_,W_,o.y.values); return [10*x for x in m[:2]],[10*x for x in z[:2]]
def load(A): proof(A); M=mlb38(); m6=mlb26(); return M,{a:ours38(m6,a) for a in A}
