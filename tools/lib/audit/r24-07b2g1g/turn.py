# 7b2g1g part 2: the bat's direction by place and side, MLB beside the bench by the same reading: each hitter and cell held: degrees an inch, a foot inside, and how the first grows with the second.   python3 -W ignore turn.py POINT
import os; os.chdir('../r24-07b2g1b'); import sys; sys.path.insert(0,'.'); from door import *
def read(D,l):
    D=D[D.ad.between(-60,60)&D.ins.between(-1.2,1.2)&D.front.between(0,60)]; cell=D.k*4+(~D.R)*2+(~D.same.astype(bool))*1; h=pd.factorize(D.batter)[0]; own=D.same.values*1.; f=D.front.values-28; I=D.ins.values
    def go(m,l2):
        X=np.column_stack([f,I,f*I,f*f/10,I*I,D.z,D.z*f,D.ad])[m]; ce=cell.values[m]; hh=h[m]
        for g in (ce,hh,ce): X=X-pd.DataFrame(X).groupby(g).transform('mean').values
        Y=X[:,-1]; X=X[:,:-1]; I_=np.linalg.pinv(X.T@X); b=I_@(X.T@Y); e=Y-X@b; U=np.zeros((h.max()+1,X.shape[1])); np.add.at(U,hh,X*e[:,None]); se=np.sqrt(np.diag(I_@(U.T@U)@I_)); print('  %-6s %-18s n %7d | an inch %.3f (%.3f) | a foot inside %+.2f (%.2f) | an inch more, each foot inside %+.3f (%.3f) = %+.0f %% | an inch more, each foot HIGHER %+.3f (%.3f) | a foot higher %+.2f | left over %.1f'%(l,l2,m.sum(),b[0],se[0],b[1],se[1],b[2],se[2],100*b[2]/b[0],b[6],se[6],b[5],e.std()))
    k=D.k.values; go(k>=0,'all'); go((k<2)&(own==1),'fastballs own'); go((k<2)&(own==0),'fastballs other'); go((k>2)&(own==1),'slow own'); go((k>2)&(own==0),'slow other')
for Y in ((2024,2025),(2026,)):
    d=swings(None,Y); d=d[d.bat_speed>=50].reset_index(drop=True); print('##',Y); read(d[(d.c>0)&d.ad.notna()],'MLB')
    if Y[0]==2024: write(d); e=told(d,run({**setup(json.load(open('out/door-%s.json'%sys.argv[1]))),'seed':1},'tn')); e['batter']=e.hid; read(e[e.c>0],'ours')
