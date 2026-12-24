# Can you tell in advance WHO a change suits? (Dec 24; the owner: some mechanics are better for some players, by build, height, earlier mechanics, pitches, weaknesses.) Rules set
# before any result: the pairs of slot.py (2022-26) and swing.py (2024-26). Change x trait, both in SDs, the change, the trait, last result and age held; players redrawn; counts
# past 3 SE (18 pitcher and 18 hitter reads, so one or two past 2 SE is luck). Traits, last season's: pitchers slot, release height (a stand-in for height), extension, fastball speed,
# sinker share of fastballs, breaking share; hitters attack angle, bat speed, swing length, tilt, strikeouts, launch angle. Plus: size of the change in either direction (is any big change costly?).
import numpy as np,pandas as pd,glob
from concurrent.futures import ProcessPoolExecutor as P
import slot,swing
def boot(J,A,y,i,key,n=300):
    ids=pd.factorize(J[key])[0]; G=[np.where(ids==k)[0] for k in range(ids.max()+1)]; r=np.random.default_rng(6); f=lambda ix:np.linalg.lstsq(A[ix],y[ix],rcond=None)[0][i]; b=f(np.arange(len(J))); return b,np.std([f(np.concatenate([G[k] for k in r.integers(0,len(G),len(G))])) for _ in range(n)])
z=lambda v:(v-v.mean())/v.std()
def go(J,ch,traits,outs,key):
    for c in ch:
        dx=(J[c+'1']-J[c]).values.astype(float); dx=dx/dx.std()
        for o in outs:
            K=J[o].notna()&J[o+'1'].notna(); L=[]
            for t in traits+['SIZE']:
                k=K if t=='SIZE' else K&J[t].notna(); j=J[k].reset_index(drop=True); d=dx[k.values]; tr=np.abs(d) if t=='SIZE' else z(j[t].values.astype(float)); y=(j[o+'1']-j[o]).values.astype(float)
                A=np.column_stack([tr if t=='SIZE' else d*tr,d]+([] if t=='SIZE' else [tr])+[np.ones(len(j)),j[o],j.age-28]).astype(float); b,s=boot(j,A,y,0,key); L.append(f'{t} {b:+.2f} ({b/s:+.1f})')
            print(f'{c} -> {o}:',' | '.join(L))
if __name__=='__main__':
    with P(4) as e: R=list(e.map(slot.f,range(2022,2027))); H=list(e.map(swing.f,[2024,2025,2026]))
    A=pd.concat([r[0] for r in R]); T=pd.concat([r[1] for r in R]); p=T.pivot_table(index=['pitcher','y'],columns='pitch_type',values='n',aggfunc='sum').fillna(0); m=pd.DataFrame({'sink':p.SI/(p.SI+p.FF).replace(0,np.nan),'brk':(p.SL+p.ST+p.CU)/p.sum(axis=1)}); v=T[T.pitch_type.isin(['FF','SI'])].groupby(['pitcher','y']).velo.max().rename('fb')
    A=A.merge(m.reset_index(),on=['pitcher','y'],how='left').merge(v.reset_index(),on=['pitcher','y'],how='left'); J=slot.pairs(A[A.n>=300],['pitcher']); print('pitchers: slot up; pairs',len(J)); go(J,['ang'],['ang','relz','ext','fb','sink','brk'],['whiff','xwoba','rv'],'pitcher')
    M=pd.concat(H); M[swing.X+swing.O]=M[swing.X+swing.O].astype(float); M=M[M.n>=250].dropna(subset=swing.X+swing.O); J=slot.pairs(M,['batter','stand']); print('hitters; pairs',len(J)); go(J,['attack','length'],['attack','batspeed','length','tilt','k','la'],['whiff','ev','xwoba'],'batter')
