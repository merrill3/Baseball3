# 7b2g1g part 2, MLB alone: what the slope of the place by side hangs on. Touched swings, each hitter and each kind-by-pair cell held (demeaned), height, gap. Slopes a foot by cell; then one form for all: ins x (1, own hand, slow, own x slow, sideways past the fastball, crossing angle, gap); how much of the cells' slopes each form tells, there and in 2026; and the same worths INSIDE cells.   python3 -W ignore cause.py
import pandas as pd,numpy as np,os
KD='four-seam sinker cutter slider curve change'.split(); PR=['RvR','RvL','LvL','LvR']; T=lambda a,k='%+.2f':' '.join(k%x for x in a)
A=pd.read_pickle('/root/w/lead.pkl'); A=A[(A.c>0)&(A.bat_speed>=60)&A.ad.notna()].copy(); f=A[A.k.isin([0,1])].groupby(['yr','pitcher','R']).tow.agg(['mean','size']); f=f[f['size']>=15]['mean']; A['dt']=(A.tow-f.reindex(pd.MultiIndex.from_arrays([A.yr,A.pitcher,A.R])).values); A=A[A.dt.notna()&A.ins.between(-1,1)].reset_index(drop=True)
A['own']=A.same.astype(float); A['pr']=(~A.R.astype(bool))*2+(~A.same.astype(bool))*1; A['slow']=((A.gap-1.5)/5).clip(0,1); A['cell']=A.k*4+A.pr
print('means by cell: toward the hitter past the fastball (in), crossing angle toward the hitter (deg)'); g=A.groupby('cell')[['dt','hin']].mean(); [print('  %-10s dt %s | crossing %s'%(KD[k],T([g.dt.get(k*4+p,np.nan) for p in range(4)],'%+5.1f'),T([g.hin.get(k*4+p,np.nan) for p in range(4)],'%+5.1f'))) for k in range(6)]
def dem(D,X): X=X-pd.DataFrame(X).groupby(D.cell.values).transform('mean').values; X=X-pd.DataFrame(X).groupby(D.hid.values).transform('mean').values; return X-pd.DataFrame(X).groupby(D.cell.values).transform('mean').values
def fit(D,cols,y='front'):
    M=dem(D,np.column_stack(cols+[D.z,D.gap,D.z*(D.k>2)])); Y=dem(D,D[[y]].values)[:,0]; I=np.linalg.pinv(M.T@M); b=I@(M.T@Y); e=Y-M@b; h=pd.factorize(D.pitcher)[0]; U=np.zeros((h.max()+1,M.shape[1])); np.add.at(U,h,M*e[:,None]); return b[:len(cols)],np.sqrt(np.diag(I@(U.T@U)@I))[:len(cols)]
F=dict(own=lambda D:D.own,slow=lambda D:D.slow,ownslow=lambda D:D.own*D.slow,sweep=lambda D:D.dt/10,crossing=lambda D:D.hin,towbreak=lambda D:D.tow/10,rise=lambda D:D.rise/10,gap=lambda D:D.gap/10,strikes=lambda D:(D.strikes==2)*1.)
S={}
for Y in ((2024,2025),(2026,)):
    D=A[A.yr.isin(Y)].copy(); D['hid']=pd.factorize(D.batter*2+D.R)[0]; n=D.cell.value_counts(); cs=[c for c in range(24) if n.get(c,0)>=1500]; D=D[D.cell.isin(cs)].reset_index(drop=True); b,e=fit(D,[(D.cell==c)*D.ins for c in cs]); S[Y]=(D,cs,b,e); w=1/e**2
    print('##',Y,len(D),'| slope of the mean place, in a foot, hitter held (error by pitchers)'); [print('  %-10s %s'%(KD[k],' | '.join('%s %+.2f (%.2f)'%(PR[c%4],b[i],e[i]) for i,c in enumerate(cs) if c//4==k))) for k in range(6)]
print('## one form for all cells: ins x (1 and the terms); told of the cells\' slopes: rms left, in a foot (alike everywhere first), 24-25 | 2026 with 24-25\'s numbers')
D0,c0,b0,e0=S[(2024,2025)]; D1,c1,b1,e1=S[(2026,)]
for nm in ([],['sweep'],['crossing'],['own'],['slow'],['own','slow'],['own','slow','ownslow'],['own','sweep'],['own','crossing'],['sweep','crossing'],['own','slow','ownslow','sweep'],['own','slow','ownslow','crossing'],['gap','sweep'],['crossing','gap'],['crossing','towbreak','gap','rise']):
    b,e=fit(D0,[D0.ins]+[D0.ins*F[k](D0) for k in nm]); o=[]
    for D,cs,bb,ee in S.values():
        t=np.array([b[0]+sum(b[j+1]*F[k](D[D.cell==c]).mean() for j,k in enumerate(nm)) for c in cs]); w=1/(ee**2+.2**2); d=bb-t; o.append((np.sqrt((w*d*d).sum()/w.sum()),t))
    print('  %-34s %.2f | %.2f | worth %s (%s)'%(' + '.join(nm) or 'nothing: one slope',o[0][0],o[1][0],T(b),T(e,'%.2f')))
print('## worth INSIDE cells (each cell its own slope), ins x: 24-25 | 2026 (error by pitchers)')
for nm in (['sweep'],['crossing'],['gap'],['rise'],['towbreak'],['sweep','crossing'],['strikes']):
    o=[]
    for D,cs,_,_ in S.values(): b,e=fit(D,[(D.cell==c)*D.ins for c in cs]+[D.ins*F[k](D) for k in nm]+[F[k](D) for k in nm]); n=len(cs); m=len(nm); o.append('%s (%s)'%(T(b[n:n+m]),T(e[n:n+m],'%.2f')))
    print('  %-20s'%'+'.join(nm),' | '.join(o))
