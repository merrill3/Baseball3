# 7b2f6i (598), part 2, added: of the bat's share by direction, how much is the middle and how much the scatter (596). Our seasons' balls (launch under 9.5) moved, by hand and speed, to MLB's middle; then stretched to MLB's spread; then laid on MLB's whole shape; read by the bench's own model.   python3 -W ignore middle.py [ARM=v0]
import sys,builtins; exec(open('rest.py').read().split("print(ARMN,'bench %.1f, its model")[0]); P=[None]
MS=[]; 
for f in range(5): MS.append(GB(max_iter=250,max_leaf_nodes=48,min_samples_leaf=150,learning_rate=.08,random_state=f).fit(A[F_!=f][X],A.t[F_!=f]))
rd=lambda g:1000*np.mean([m.predict_proba(B.assign(g=np.clip(g,-46,46))[X])[:,1].mean() for m in MS]); bd=[0,70,85,95,140]; ka,kb=[d.R.values*10+np.digitize(d.ev,bd) for d in (A,B)]
def move(sel,how):
    g=B.g.values.copy()
    for k in np.unique(kb):
        if not sel(k): continue
        a,z=A.g.values[ka==k],B.g.values[kb==k]; n=z-z.mean()
        g[kb==k]=z.mean()*0+(a.mean()+n if how=='middle' else a.mean()+n*a.std()/z.std() if how=='spread' else np.quantile(a,(np.argsort(np.argsort(z,kind='stable'),kind='stable')+.5)/len(z)))
    return g
print(ARMN,'as they are %.1f'%rd(B.g.values)); 
for n,sel in (('all speeds',lambda k:True),('85 up',lambda k:k%10>=3),('under 85',lambda k:k%10<3)): print('  %-10s to MLB\'s middle %.1f, and its spread %.1f, and its whole shape %.1f'%(n,*[rd(move(sel,h)) for h in ('middle','spread','shape')]))
for k in np.unique(kb): a,z=A.g.values[ka==k],B.g.values[kb==k]; print('   ','R' if k>=10 else 'L','%d to %d mph'%(bd[k%10-1],bd[k%10]),'middle, spread: MLB %+.1f %.1f, seasons %+.1f %.1f'%(a.mean(),a.std(),z.mean(),z.std()))
