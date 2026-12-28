# 7b2g1h steps 2 and 3, MLB alone: how much the bat turns an inch, at the middle of the plate and 2.4 ft up; its extra by side, by height, by the ball's angle down; hitter and cell held; errors by pitchers and by hitters. Height centered (564's turn.py wasn't).   python3 -W ignore turn2.py
import pandas as pd,numpy as np
A=pd.read_pickle('/root/w/lead.pkl'); A=A[(A.bat_speed>=50)&A.ad.between(-60,60)&A.ins.between(-1.2,1.2)&A.front.between(0,60)&A.vaa.notna()].copy(); A['cell']=A.k*4+(~A.R.astype(bool))*2+(~A.same.astype(bool))*1
def go(D,l,names,cut=28.8,every=False):
    f=(D.front-cut); I=D.ins; z=D.z-2.4; V=-(D.vaa-D.groupby('cell').vaa.transform('mean')); C=dict(turn=f,side=f*I,height=f*z,down=f*V,speed=f*(D.v-88)/10,curve=f*f/10,foot=I,up=z,dn=V,ins2=I*I)
    X=np.column_stack([C[n] for n in names]+[D.ad]).astype(float); h=pd.factorize(D.batter*2+D.R)[0]
    for g in (D.cell.values,h,D.cell.values): X=X-pd.DataFrame(X).groupby(g).transform('mean').values
    Y=X[:,-1]; X=X[:,:-1]; J=np.linalg.pinv(X.T@X); b=J@(X.T@Y); e=Y-X@b; E=[]
    for q in (pd.factorize(D.pitcher)[0],h): U=np.zeros((q.max()+1,X.shape[1])); np.add.at(U,q,X*e[:,None]); E.append(np.sqrt(np.diag(J@(U.T@U)@J)))
    print('  %-30s %s | left over %.2f'%(l,'  '.join('%s %+.3f (%.3f, %.3f)'%(n,b[i],E[0][i],E[1][i]) for i,n in enumerate(names) if n not in('ins2','curve')),e.std()))
B=['turn','side','height','speed','curve','foot','up','ins2']
for Y in ((2024,2025),(2026,)):
    D=A[A.yr.isin(Y)]; t=D[D.c>0]; print('##',Y,'touched; degrees an inch (turn), and its extra a foot inside, a foot higher, a degree steeper, 10 mph faster; errors by pitchers, by hitters')
    go(t,'plain: place, side, height',['turn','foot','up']); go(t,'the form',B); go(t,'height out',[x for x in B if x!='height']); go(t,'angle down in place of height',[x if x!='height' else 'down' for x in B if x!='up']+['dn']); go(t,'height and angle down',B+['down','dn'])
    for l,m in (('fastballs',t.k<2),('slow',t.k>2),('own hand',t.same.astype(bool)),('other hand',~t.same.astype(bool)),('right-handed hitters',t.R.astype(bool)),('left-handed hitters',~t.R.astype(bool)),('LvL sinkers',t.cell==6)): go(t[m],l,B)
    go(D[D.c==0],'missed',B); go(D,'every swing',B)
