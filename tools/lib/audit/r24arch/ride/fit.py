# (The four-seamer's own vertical draw is 0 inches in the engine, ev = 0, so it has no column.)
# python3 fit.py FILE...: whiff points (weighted by swings) on each part of the four-seamer's ride, inches; season means removed.
import json,sys
R=[]
for i,f in enumerate(sys.argv[1:]):
    for x in json.load(open(f)):
        if x['n']>=250 and x['sw']>=80: x['s']=i; x['wh']=100*x['wh']/x['sw']; R.append(x)
def ols(cols,y='wh'):
    S=sorted({r['s'] for r in R}); X=[]
    for r in R: X.append([1.0*(r['s']==s) for s in S]+[c(r) for c in cols])
    k=len(X[0]); w=[r['sw'] for r in R]
    A=[[sum(wi*a[i]*a[j] for wi,a in zip(w,X)) for j in range(k)]+[1.0*(i==j) for j in range(k)] for i in range(k)]
    b=[sum(wi*a[i]*r[y] for wi,a,r in zip(w,X,R)) for i in range(k)]
    for i in range(k):
        p=max(range(i,k),key=lambda q:abs(A[q][i])); A[i],A[p]=A[p],A[i]; d=A[i][i]; A[i]=[v/d for v in A[i]]
        for q in range(k):
            if q!=i:
                f=A[q][i]; A[q]=[u-f*v for u,v in zip(A[q],A[i])]
    I=[r[k:] for r in A]; be=[sum(I[i][j]*b[j] for j in range(k)) for i in range(k)]
    e=[r[y]-sum(u*v for u,v in zip(be,a)) for r,a in zip(R,X)]
    M=[[sum((wi*ei)**2*a[i]*a[j] for wi,ei,a in zip(w,e,X)) for j in range(k)] for i in range(k)]
    se=[sum(I[i][p]*M[p][q]*I[i][q] for p in range(k) for q in range(k))**.5 for i in range(k)]
    return list(zip(be,se))[len(S):]
g=lambda n:(lambda r:r[n])
def show(n,names,cols,y='wh'): print(n,' '.join(f'{a} {b:+.2f}±{s:.2f}' for a,(b,s) in zip(names,ols(cols,y))))
print('pitchers',len(R))
show('as R2.4m part 4 (ivb; velo, arm):',['ivb'],[g('ivb'),g('v'),g('aa')])
nm=['efficiency','Mastery in','Spin z','own side','velo','arm','ext']; c=[g(x) for x in('eff','qm','spin','ownh','v','aa','ext')]
show('by source:',nm,c); show('ivb by source:',nm,c,'ivb'); show('move by source:',nm,c,'move'); show('vaa by source:',nm,c,'vaa')
import math
wt=[r for r in R]; m={s:sum(r['wh'] for r in R if r['s']==s)/sum(r['s']==s for r in R) for s in {r['s'] for r in R}}
v=sum((r['wh']-m[r['s']])**2 for r in R)/len(R); nz=sum(r['wh']*(100-r['wh'])/r['sw'] for r in R)/len(R)
print(f"FF whiff %: mean {sum(m.values())/len(m):.1f}, SD across pitchers {math.sqrt(v):.2f}, less sampling noise {math.sqrt(max(0,v-nz)):.2f}")
