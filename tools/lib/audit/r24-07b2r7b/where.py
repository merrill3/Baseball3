# 7b2r7b part 4: which part of the rule the misses are in, and one number three ways, on an arm's own flies against MLB 2024 and 2025 (2026 beside, never used).   python3 -W ignore where.py > out/where.txt
import sys; from count import *
X=ours('hbr'); H=ours('hbf'); M=behind.R[~behind.R.off.astype(bool)]; ok=lambda d:(d.lead=='made')
print('FROM SECOND, the lead made it: flies | the throw behind the lead, of 100 | he goes when it is, when it is not | his seconds to spare as he sees them, less his ask, throw at him: 25th 50th 75th | the lead\'s seconds, 25th 50th 75th | MLB goes')
q=lambda x:' '.join('%5.2f'%v for v in x.quantile([.25,.5,.75]))
for st,nm in ((ST[:2],'second'),(ST[3:4],'first, man on third'),(ST[4:],'first, man on second')):
    print(nm)
    for p,n in F:
        for a,b,k in zip(ED[:-1],ED[1:],DN):
            c=lambda d:d.st.isin(st)&ok(d)&(d.pos==p)&(d.far>=a)&(d.far<b); x=X[c(X)]; w=x[x.leadm>=.4]; z=x[x.leadm<.4]
            print('  %-7s%-7s [%3d] | %3.0f | %3.0f %3.0f | %s | %s | %3.0f'%(n,k,len(x),100*len(w)/max(1,len(x)),100*w.go.mean(),100*z.go.mean(),q((w.est-w.ask)),q(x.leadm),100*M[c(M)].go.mean()))
r=H[(H.leadgo==1)&(H.leadm>=.4)]; r=r.drop_duplicates('ab'); print('hbf: the lead went with .4 or more to spare and a man behind: %d flies, put out %d; with less: %d, put out %d'%(len(r),(r.leadend==0).sum(),*(lambda t:(len(t),(t.leadend==0).sum()))(H[(H.leadgo==1)&(H.leadm<.4)].drop_duplicates('ab'))))
print('hbr, the man on first, thrown at: his seconds as they were, 10 25 50 75 90 of 100: '+' '.join('%.2f'%v for v in X[(X.st.isin(ST[2:]))&(X['at']==1)].m.quantile([.1,.25,.5,.75,.9]))+'; from second: '+' '.join('%.2f'%v for v in X[(X.st.isin(ST[:2]))&(X['at']==1)].m.quantile([.1,.25,.5,.75,.9])))
