# Layers 1 (body) and 5 (age) of "who does a change suit" (Dec 24). Rules set before any result: a hitter's height from the 2026 zone (top = 53.5 % of height, if it is fixed for each hitter);
# height against the swing between hitters; change x height as fit.py (3 SE, 6 reads). Age: how far players change by age group, the noise of a season (odd against even games) taken out, players redrawn.
import numpy as np,pandas as pd,glob
from concurrent.futures import ProcessPoolExecutor as P
import slot,swing,fit
def zt(p): return pd.read_csv(p,sep='\t',usecols=['batter','sz_top','sz_bot'])
def half(y):
    c='cache-v3' if y<2024 else 'cache'; d=pd.concat([pd.read_csv(p,sep='\t',usecols=['game_pk','pitcher','arm_angle']) for p in glob.glob(f'/root/b3-audit/{c}/pitches-{y}*.tsv.gz')]).dropna(); d['o']=d.game_pk%2; g=d.groupby(['pitcher','o']).arm_angle.mean().unstack(); g['y']=y; return g.reset_index()
def halfs(y):
    d=pd.concat([pd.read_csv(p,sep='\t',usecols=['game_pk','batter','stand','bat_speed','attack_angle','swing_length']) for p in glob.glob(f'/root/b3-audit/cache/pitches-{y}*.tsv.gz')]).dropna(); d=d[d.bat_speed>=50]; d['o']=d.game_pk%2; g=d.groupby(['batter','stand','o'])[['attack_angle','swing_length']].mean().unstack(); g.columns=[f'{a}{b}' for a,b in g.columns]; g['y']=y; return g.reset_index()
def ages(J,c,h0,h1,key,lab):
    dx=(J[c+'1']-J[c]).astype(float); nv=((J[h0]-J[h1])**2+(J[h0+'1']-J[h1+'1'])**2).astype(float)/4; r=np.random.default_rng(8)
    for a,b in [(20,25),(26,28),(29,31),(32,45)]:
        k=J.age.between(a,b); q=J[k]; v=(dx[k]**2-nv[k]); f=lambda s:np.sign(s.mean())*abs(s.mean())**.5; w=v.groupby(q[key]).agg(['sum','size']).values; bs=[]
        for _ in range(400): t=w[r.integers(0,len(w),len(w))]; m=t[:,0].sum()/t[:,1].sum(); bs.append(np.sign(m)*abs(m)**.5)
        print(f'  {lab} age {a}-{b}: pairs {k.sum()}, real change {f(v):.2f} se {np.std(bs):.2f}')
if __name__=='__main__':
    with P(4) as e: z=pd.concat(e.map(zt,glob.glob('/root/b3-audit/cache/pitches-2026*.tsv.gz'))); R=list(e.map(slot.f,range(2022,2027))); H=pd.concat(e.map(swing.f,[2024,2025,2026])); h=pd.concat(e.map(half,range(2022,2027))); s=pd.concat(e.map(halfs,[2024,2025,2026]))
    g=z.dropna().groupby('batter'); t=g.sz_top.median(); print('zone top inside a hitter SD (median)',round(g.sz_top.std().median(),4),'bottom/top',round((g.sz_bot.median()/t).median(),4),'height in: ',(t/.535*12).quantile([.05,.25,.5,.75,.95]).round(1).tolist()); ht=(t/.535*12).rename('height')
    print('check: Judge 79, Altuve 66, Soto 74, Arraez 70 ->',[round(ht.get(i,np.nan),1) for i in [592450,514888,665742,650333]])
    H[swing.X+swing.O]=H[swing.X+swing.O].astype(float); M=H[H.n>=250].dropna(subset=swing.X+swing.O).merge(ht.reset_index(),on='batter'); L=M.groupby('batter')[swing.X+swing.O+['height']].mean(); print('height against, between hitters',len(L)); print(L.corr().height.round(2).to_dict())
    lo,hi=L[L.height<71],L[L.height>=75]; print('under 5-11',len(lo),lo.mean().round(2).to_dict()); print('6-3 and up',len(hi),hi.mean().round(2).to_dict())
    J=slot.pairs(M,['batter','stand']); fit.go(J,['attack','length'],['height'],['whiff','ev','xwoba'],'batter')
    A=pd.concat([r[0] for r in R]); A=A[A.n>=300].merge(h.rename(columns={0:'a',1:'b'}),on=['pitcher','y']).dropna(subset=['a','b']); print('AGE'); ages(slot.pairs(A,['pitcher']),'ang','a','b','pitcher','arm slot, degrees')
    S=H[H.n>=250].merge(s,on=['batter','stand','y']); K=slot.pairs(S,['batter','stand']); ages(K,'attack','attack_angle0','attack_angle1','batter','attack angle, degrees'); ages(K,'length','swing_length0','swing_length1','batter','swing length, ft')
