# MLB's side (state.md 414): python3 mlb.py ROWS.json (r24arch/mastery.js's output). Four-seam whiff points per inch of ride: across pitchers, and
# within the same pitcher from one season to the next (velocity, arm angle and arm-side run held); 95% bootstrap over pitchers.
import json,sys,random
R=[r for r in json.load(open(sys.argv[1])) if r['t']=='FF' and r['aa'] is not None]
def fit(X,y):
    k=len(X[0]); A=[[sum(a[i]*a[j] for a in X) for j in range(k)]+[sum(a[i]*t for a,t in zip(X,y))] for i in range(k)]
    for i in range(k):
        p=max(range(i,k),key=lambda q:abs(A[q][i])); A[i],A[p]=A[p],A[i]
        for q in range(k):
            if q!=i:
                f=A[q][i]/A[i][i]; A[q]=[u-f*v for u,v in zip(A[q],A[i])]
    return A[0][k]/A[0][0]
ys=('2024','2025','2026'); F=('ivb','v','aa','hb')
def across(r): return ([r[f] for f in F]+[1.0*(r['y']==y) for y in ys],100*r['whiff'])
by={}
for r in R: by.setdefault(r['key'],{})[r['y']]=r
D=[(k,[b[f]-a[f] for f in F]+[1.0,1.0*(y1=='2026')],100*(b['whiff']-a['whiff'])) for k,d in by.items() for y0,y1 in zip(ys,ys[1:]) if y0 in d and y1 in d for a,b in[(d[y0],d[y1])]]
AC=[(r['key'],)+across(r) for r in R]
for n,T in(('across pitchers',AC),('within pitcher, year to year',D)):
    g={}
    for k,x,y in T: g.setdefault(k,[]).append((x,y))
    K=list(g); rnd=random.Random(1); e=fit([x for _,x,_ in T],[y for *_,y in T]); b=[]
    for _ in range(500):
        s=[z for k in rnd.choices(K,k=len(K)) for z in g[k]]; b.append(fit([x for x,_ in s],[y for _,y in s]))
    b.sort(); print(f'{n}: n {len(T)}, whiff points an inch {e:.2f} [{b[12]:.2f}, {b[487]:.2f}]')
