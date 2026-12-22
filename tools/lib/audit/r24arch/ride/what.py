# What separates MLB pitchers' whiffs by type (state.md 415): python3 what.py ROWS.json (r24arch/mastery.js's output, 2024-26). Season means removed.
# R2 of whiff % on speed and shape, the SD left, how the left-over repeats for the same pitcher a year later; and the tails of movement.
import json,sys,math
A=json.load(open(sys.argv[1]))
def ols(X,y):
    k=len(X[0]); M=[[sum(a[i]*a[j] for a in X) for j in range(k)]+[sum(a[i]*t for a,t in zip(X,y))] for i in range(k)]
    for i in range(k):
        p=max(range(i,k),key=lambda q:abs(M[q][i])); M[i],M[p]=M[p],M[i]
        for q in range(k):
            if q!=i:
                f=M[q][i]/M[i][i]; M[q]=[u-f*v for u,v in zip(M[q],M[i])]
    return [M[i][k]/M[i][i] for i in range(k)]
def sd(v): m=sum(v)/len(v); return math.sqrt(sum((x-m)**2 for x in v)/len(v))
def cor(p):
    x,y=zip(*p); mx,my=sum(x)/len(x),sum(y)/len(y); return sum((a-mx)*(b-my) for a,b in p)/math.sqrt(sum((a-mx)**2 for a in x)*sum((b-my)**2 for b in y))
sets={'speed':['v'],'+ivb hb slot':['v','ivb','hb','aa'],'+VAA':['v','ivb','hb','aa','vaa'],'+spin, location spread':['v','ivb','hb','aa','vaa','spin','locSd']}
for t in ('FF','SI','FC','SL','ST','CU','CH','FS'):
    R=[r for r in A if r['t']==t and r['aa'] is not None]; out=[]
    ys=sorted({r['y'] for r in R})
    def ctr(f): 
        m={y:sum(r[f] for r in R if r['y']==y)/sum(r['y']==y for r in R) for y in ys}; return [r[f]-m[r['y']] for r in R]
    w=[100*x for x in ctr('whiff')]; C={f:ctr(f) for f in sets['+spin, location spread']}
    for n,fs in sets.items():
        X=list(zip(*[C[f] for f in fs])); b=ols(X,w); e=[y-sum(u*v for u,v in zip(b,x)) for x,y in zip(X,w)]
        out.append(f"{n} {1-(sd(e)/sd(w))**2:.2f}")
    X=list(zip(*[C[f] for f in sets['+VAA']])); b=ols(X,w); e=[y-sum(u*v for u,v in zip(b,x)) for x,y in zip(X,w)]
    d={(r['key'],int(r['y'])):(z,q) for r,z,q in zip(R,e,w)}; P=[(d[k],d[(k[0],k[1]+1)]) for k in d if (k[0],k[1]+1) in d]
    def ku(f):
        v=C[f]; s=sd(v); return f"{sum(x**4 for x in v)/len(v)/s**4-3:+.1f} (>2.5 SD {100*sum(abs(x)>2.5*s for x in v)/len(v):.1f}%)"
    b1=ols(list(zip(C['v'],C['aa'])),C['ivb']); 
    print(f"{t} n {len(R)} whiff SD {sd(w):.1f} | R2 "+', '.join(out)+f" | left SD {sd(e):.1f} | repeats n {len(P)}: whiff {cor([(a[1],b[1]) for a,b in P]):.2f}, left-over {cor([(a[0],b[0]) for a,b in P]):.2f} | excess kurtosis ivb {ku('ivb')}, hb {ku('hb')}")
