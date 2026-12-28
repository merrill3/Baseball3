# 7b2g1f: is "-.62 to -.09 with the pitcher held" the pitcher's own place, or only which pitchers get weight? The same swings, the same weights (each pitcher by n_ff n_si / (n_ff + n_si), split evenly over the pitcher's balls of a kind), hitter held only against hitter and pitcher held; and four-seamers and sinkers alone.   python3 -W ignore samechk.py [2026]
from cand import *
t=d[d.k.isin([0,1])].copy(); t['lhp']=(t.R!=t.same)*1.
hu=t.groupby('lhp').fb.mean(); t['fbrel']=t.fb-t.lhp.map(hu)
def est(t,w,ids,cols,it=60,who='sik'):
    V=lambda c:t[c].values.astype(float); s1=(t.k==1).values*1.; B=np.column_stack([S(V('ins'),8),S(V('z'),8),S(V('gap'),6),V('fbrel')]); Z=[B,V('same')] if t.k.nunique()==1 else [B,B*s1[:,None],V('same'),V('same')*s1,s1,s1*V('R')]
    if t.k.nunique()==1: Z.append(V('lhp'))
    else: Z+= ([V('lhp')] if len(ids)==1 else [])+[s1*V('lhp')]
    M=np.column_stack(Z+[V('front')]); fs=[pd.factorize(i)[0] for i in ids]; ns=[np.bincount(f,w) for f in fs]
    for _ in range(it if len(ids)>1 else 1):
        for f,n in zip(fs,ns): M=M-np.column_stack([np.bincount(f,w*M[:,j])/n for j in range(M.shape[1])])[f]
    y=M[:,-1]; A=M[:,:-1]; I=np.linalg.pinv((A*w[:,None]).T@A); b=I@(A.T@(w*y)); e=y-A@b; h=pd.factorize(t.pitcher)[0]; U=np.zeros((h.max()+1,A.shape[1])); np.add.at(U,h,A*(w*e)[:,None]); return '%+.2f (%.2f)'%(b[-1],np.sqrt((I@(U.T@U)@I)[-1,-1]))
pc=t.groupby(['pitcher','k']).size().unstack().fillna(0)
print('##',Y)
for lo in (40,10):
    z=t[t.pitcher.isin(pc[(pc[0]>=lo)&(pc[1]>=lo)].index)].reset_index(drop=True); n=z.groupby(['pitcher','k']).v.transform('size').values; h=pc.loc[z.pitcher]; w=(h[0]*h[1]/(h[0]+h[1])).values/n; w/=w.mean(); one=np.ones(len(z))
    print('  pitchers with %d of each: %d left-handed | sinker less four-seamer, left- less right-handers: hitter held, each ball alike %s; pitcher\'s even weight %s; hitter AND pitcher held %s'%(lo,z[z.lhp==1].pitcher.nunique(),est(z,one,(z.id,),0),est(z,w,(z.id,),0),est(z,one,(z.id,z.pitcher),0)))
    for k in (0,1): q_=z[z.k==k]; m=(z.k==k).values; print('      %s alone: each ball alike %s; even weight %s'%(KN[k],est(q_,one[m],(q_.id,),0),est(q_,w[m]/w[m].mean(),(q_.id,),0)))
z=t[t.k==1]; g=pc.loc[z.pitcher]; few=(g[0]<40).values
for l,m in (('throws under 40 four-seamers',few),('40 or more',~few)): q_=z[m]; print('  sinkers, a pitcher who %s: %s | %d left-handed pitchers, %d of their balls'%(l,est(q_,np.ones(len(q_)),(q_.id,),0),q_[q_.lhp==1].pitcher.nunique(),(q_.lhp==1).sum()))
