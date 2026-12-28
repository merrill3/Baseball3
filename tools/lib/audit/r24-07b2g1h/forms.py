# 7b2g1h step 1: the place by side, the hand or the ball's angle: MLB alone, touched, each hitter and kind-by-pair cell held, height and gap held. Forms set on 2024-25, read there and on 2026 with those numbers; cell by cell. Then the worth of the angle INSIDE cells (side squared held, since a ball inside has the greater angle by itself).   python3 -W ignore forms.py [all]
import pandas as pd,numpy as np,sys
KD='four-seam sinker cutter slider curve change'.split(); PR=['RvR','RvL','LvL','LvR']; T=lambda a,k='%+.2f':' '.join(k%x if x==x else '    .' for x in a)
A=pd.read_pickle('/root/w/lead.pkl'); A=A[(A.bat_speed>=60)&A.ad.notna()].copy() if 'all' in sys.argv else A[(A.c>0)&(A.bat_speed>=60)&A.ad.notna()].copy()
f=A[A.k.isin([0,1])].groupby(['yr','pitcher','R']).tow.agg(['mean','size']); f=f[f['size']>=15]['mean']; A['dt']=(A.tow-f.reindex(pd.MultiIndex.from_arrays([A.yr,A.pitcher,A.R])).values)/10
A=A[A.dt.notna()&A.ins.between(-1,1)&A.hin.notna()&A.release_pos_x.notna()&A.release_extension.notna()].reset_index(drop=True); sg=np.where(A.R,-1.,1.)
A['own']=A.same.astype(float); A['cell']=A.k*4+(~A.R.astype(bool))*2+(~A.same.astype(bool))*1; A['slow']=((A.gap-1.5)/5).clip(0,1); D=60.5-A.release_extension-17/12
A['haa']=A.hin; A['chord']=np.degrees(np.arctan((A.ins-A.release_pos_x*sg)/D)); A['brk']=A.haa-A.chord; A['chslow']=A.chord*A.gap; A['osl']=A.own*A.slow; A['ofast']=A.own*(1-A.slow); A['line']=np.degrees(np.arctan(-A.release_pos_x*sg/D)); A['lslow']=A.line*A.gap
def dem(D,X):
    c,h=D.cell.values,D.hid.values
    for g in (c,h,c): X=X-pd.DataFrame(X).groupby(g).transform('mean').values
    return X
def fit(D,cols):
    M=dem(D,np.column_stack(cols+[D.z,D.gap,D.z*(D.k>2)]).astype(float)); Y=dem(D,D[['front']].values)[:,0]; I=np.linalg.pinv(M.T@M); b=I@(M.T@Y); e=Y-M@b; h=pd.factorize(D.pitcher)[0]; U=np.zeros((h.max()+1,M.shape[1])); np.add.at(U,h,M*e[:,None]); n=len(cols); return b[:n],np.sqrt(np.diag(I@(U.T@U)@I))[:n]
S=[]
for Y in ((2024,2025),(2026,)):
    d=A[A.yr.isin(Y)].copy(); d['hid']=pd.factorize(d.batter*2+d.R)[0]; n=d.cell.value_counts(); cs=[c for c in range(24) if n.get(c,0)>=1500]; d=d[d.cell.isin(cs)].reset_index(drop=True); b,e=fit(d,[(d.cell==c)*d.ins for c in cs]); S.append((d,cs,b,e))
print('## MLB\'s slopes, in a foot (24-25; error by pitchers) and the ball\'s angle toward the hitter, degrees'); d,cs,b,e=S[0]; mh=d.groupby('cell').haa.mean()
for k in range(6): print('  %-10s %s'%(KD[k],' | '.join('%s %+.2f (%.2f) at %+.1f'%(PR[c%4],b[i],e[i],mh[c]) for i,c in enumerate(cs) if c//4==k)))
FM={'one slope':[], '(a) own hand':['own'], '(a) own hand, sideways':['own','dt'], '(b) own hand, fast and slow':['ofast','osl'], '(b) and slow by itself':['ofast','osl','slow'], '(b) and sideways':['ofast','osl','dt'], '(b), slow, sideways':['ofast','osl','slow','dt'], '(c) the angle':['haa'], '(c) line and break apart':['chord','brk'], '(d) angle, line x slow':['haa','chslow'], '(d) apart, and slow by itself':['chord','brk','chslow','slow'], '(d) and own hand, fast and slow':['haa','chslow','ofast','osl']}
print('## forms, swing by swing: numbers x feet inside; what each leaves over in the slopes (rms, in a foot, cells alike) 24-25 | 2026 with the same numbers; most by one cell; then left over cell by cell (MLB less the form), RvR RvL LvL LvR')
for nm,c in FM.items():
    D0=S[0][0]; w,er=fit(D0,[D0.ins]+[D0.ins*D0[x] for x in c]+([D0.ins**2] if any(x in ('haa','chord','chslow') for x in c) else [])); n=1+len(c); o=[]
    for d,cs,b,e in S:
        g=d.groupby('cell')[c].mean() if c else None; t=np.array([w[0]+sum(w[j+1]*g.loc[q,x] for j,x in enumerate(c)) for q in cs]); r=pd.Series(b-t,index=cs); o.append(r)
    print('  %-34s %.2f | %.2f | most %.1f, %.1f | %s = %s (%s)'%(nm,*[np.sqrt((r**2).mean()) for r in o],*[r.abs().max() for r in o],' '.join(['1']+c),T(w[:n]),T(er[:n],'%.2f')))
    if c: [print('        %s  %s'%(l,' | '.join('%s %s'%(KD[k][:6],T([r.get(k*4+p,np.nan) for p in range(4)],'%+.1f')) for k in range(6)))) for l,r in zip(('24-25','2026 '),o)]
print('## worth of a degree INSIDE cells (each cell its own slope; side squared held), in a foot: 24-25 | 2026 (error by pitchers); all, fastballs, slow')
for x in ('haa','line','brk','dt'):
    o=[]
    for d,cs,_,_ in S:
        for q in (d.k>=0,d.k<2,d.k>2): z=d[q].reset_index(drop=True); cc=sorted(z.cell.unique()); b,e=fit(z,[(z.cell==c)*z.ins for c in cc]+[(z.cell==c)*z.ins**2 for c in cc]+[z[x],z.ins*z[x]]); o.append('%+.2f (%.2f)'%(b[-1],e[-1]))
    print('  %-6s %s | %s'%(x,'  '.join(o[:3]),'  '.join(o[3:])))
