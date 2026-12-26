# Question 4: the mean place by count against the pitcher's own 0-0, toward the arm side and up.   python3 q4.py MLB.pkl OURS.pkl
import sys; from base10a import *
def means(D,by):
    g=D.groupby(by+['c'],observed=True).agg(n=('a','size'),a=('a','mean'),z=('z','mean')).reset_index(); b=g[g.c==0].rename(columns={'n':'n0','a':'a0','z':'z0'}).drop(columns='c'); g=g.merge(b,on=by); g['w']=g.n*g.n0/(g.n+g.n0); g=g[(g.n>=3)&(g.n0>=8)]; g['da']=(g.a-g.a0)*g.w; g['dz']=(g.z-g.z0)*g.w; return g
M,O=[pd.read_pickle(p) for p in sys.argv[1:3]]; K=['y','pitcher','t','same']; m,o=means(M,K),means(O,K); CS=(1,2,10,11,12,20,21,22,30,31,32); r=lambda q:(q.da.sum()/q.w.sum(),q.dz.sum()/q.w.sum())
print('side then height, MLB / ours, feet off his own 0-0; * ours off by more than .1; (yy) how far the three MLB years range')
for s in (True,False):
    print('same side' if s else 'other side')
    for t in T:
        L=[]
        for c in CS:
            a,b=m[(m.t==t)&(m.same==s)&(m.c==c)],o[(o.t==t)&(o.same==s)&(o.c==c)]
            if a.n.sum()<300 or b.n.sum()<300: continue
            A,B=r(a),r(b); Y=np.array([r(a[a.y==y]) for y in a.y.unique()]); w=np.ptp(Y,axis=0); L.append('%d-%d %+.2f/%+.2f%s %+.2f/%+.2f%s (%.2f %.2f)'%(c//10,c%10,A[0],B[0],'*' if abs(A[0]-B[0])>.1 else '',A[1],B[1],'*' if abs(A[1]-B[1])>.1 else '',*w))
        z=lambda D:D[(D.t==t)&(D.same==s)&(D.c==0)][['a','z']].mean(); print(' ',t,'0-0 at MLB %.2f %.2f ours %.2f %.2f |'%(*z(M),*z(O)),' | '.join(L))
