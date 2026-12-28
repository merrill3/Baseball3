# 7b2g1g part 2, the guard: are the two side numbers survivors' work? The same readings on touched, missed and all swings; and pitches by where they were thrown to (only the middle heights); by count.   python3 -W ignore guard.py
import os; os.chdir('../r24-07b2g1b'); import sys; sys.path.insert(0,'.'); from door import *
def go(D,l):
    D=D[D.ins.between(-1,1)&D.front.between(-5,70)&D.ad.between(-70,70)]; D=D.assign(dt=sweep(D)/10); H=pd.factorize(D.batter*2+D.R)[0]; pi=pd.factorize(D.pitcher)[0]; ce=(D.k*4+(~D.R)*2+(~D.same.astype(bool))*1).values
    own=D.same.values*1.; I=D.ins.values; f=D.front.values-28; o=[]
    for y,X,j in ((D.front.values,[I,I*own,I*D.dt.values,D.z.values,D.gap.values],1),(D.ad.values,[f,I,f*I,f*f/10,I*I,D.z.values,D.z.values*f],2)):
        X=np.column_stack(X+[y]).astype(float)
        for g in (ce,H,ce): X=X-pd.DataFrame(X).groupby(g).transform('mean').values
        Y=X[:,-1]; X=X[:,:-1]; A=np.linalg.pinv(X.T@X); b=A@(X.T@Y); e=Y-X@b; U=np.zeros((pi.max()+1,X.shape[1])); np.add.at(U,pi,X*e[:,None]); o.append('%+.2f (%.2f)'%(b[j],np.sqrt((A@(U.T@U)@A)[j,j])))
    print('  %-34s n %7d | own hand x side, in a foot %s | the turn, degrees an inch a foot %s'%(l,len(D),*o))
for Y in ((2024,2025),(2026,)):
    d=swings(None,Y); d=d[(d.bat_speed>=50)&d.ad.notna()].reset_index(drop=True); print('##',Y); go(d[d.c>0],'touched'); go(d[d.c==0],'missed'); go(d,'ALL'); go(d[d.c==2],'fair'); go(d[(d.c>0)&d.z.between(2,3)],'touched, middle heights')
    for s in range(3): go(d[(d.c>0)&(d.strikes==s)],'touched, %d strikes'%s)
    go(d[(d.c>0)&d.R],'touched, right-handed hitters'); go(d[(d.c>0)&~d.R],'touched, left-handed hitters')
