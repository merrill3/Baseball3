import pandas as pd,glob,sys
from concurrent.futures import ProcessPoolExecutor as P
C=['game_pk','game_date','stand','p_throws','woba_value','woba_denom','pitch_type','plate_x','plate_z','batter','events','balls','strikes']
def f(a):
    y,g=a; d=pd.concat([pd.read_csv(p,sep='\t',usecols=C) for p in glob.glob(g)]); e=d[d.woba_denom>0]
    q=lambda m:m.woba_value.sum()/m.woba_denom.sum(); s=lambda b,p:e[(e.stand==b)&(e.p_throws==p)]
    L=q(s('L','R'))-q(s('L','L')); R=q(s('R','L'))-q(s('R','R'))
    opp=(d.stand!=d.p_throws).mean(); sw=d.groupby('batter').stand.nunique(); swsh=d.batter.isin(sw[sw>1].index).mean()
    x=d.plate_x*12*d.p_throws.map({'R':-1,'L':1}); same=d.stand==d.p_throws
    r=' '.join(f"{t}: same {x[(d.pitch_type==t)&same].mean():+.1f} opp {x[(d.pitch_type==t)&~same].mean():+.1f}" for t in ['FF','SI','SL','ST','CH'])
    return f"{y} | edge LHB {L:.3f} RHB {R:.3f} | opposite {100*opp:.1f}% LHB {100*(d.stand=='L').mean():.1f} LHP {100*(d.p_throws=='L').mean():.1f} switch {100*swsh:.1f} | arm-side in: {r}"
if __name__=='__main__':
    J=[(y,f'/root/b3-audit/{c}/pitches-{y}*.tsv.gz') for y,c in [(2021,'cache-v3'),(2022,'cache-v3'),(2023,'cache-v3'),(2024,'cache'),(2025,'cache'),(2026,'cache')]]
    with P(3) as e: print('\n'.join(e.map(f,J)))
