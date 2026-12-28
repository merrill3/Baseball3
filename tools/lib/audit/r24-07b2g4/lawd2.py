# 7b2g4: every low ball the bat touched, fair and foul; MLB's (a foul has no direction, and may have glanced back) and ours (every ball not glanced).   from lawd2 import *
from lawd import *
def lowMLB():
    M=real((2024,2025,2026)); m=M[(M.c>0)&M.ev.notna()&M.la.notna()&(M.la<=9)&M.ad.notna()&M.aa.notna()&M.front.notna()&(M.bat>=50)].copy(); b=mlb()[['game_pk','at_bat_number','land']]; f=m[m.c==2].drop(columns=['land']).merge(b,on=['game_pk','at_bat_number']); f=f[f.land.abs()<=45]; o=m[m.c==1].copy(); o['land']=np.nan; f['F']=1; o['F']=0; return pd.concat([f,o],ignore_index=True)
def lowOURS(arm='g8a',seeds=(104,105,106,107)):
    x=played(arm,list(seeds)); x=x[(x.r>=2)&(x.la<9.5)&~x.parkname.str.contains('Mile|Denver|Colorado')&x.bat.notna()].reset_index(drop=True); x['F']=(x.c==2)*1; x['ad']=x.adt; x['aa']=x.aat; return x
def lawL(C,x,z,path=0.):   # `lost`, `turned` may have a ground side too
    lo=C.get('low') or {}
    if 'lost' in lo or 'turned' in lo: air=1/(1+np.exp((10-x['la'])/2)); C=dict(C); C['lost']=C['lost']*air+lo.get('lost',C['lost'])*(1-air); C['turned']=C['turned']*air+lo.get('turned',C['turned'])*(1-air); C['low']={k:v for k,v in lo.items() if k not in ('lost','turned')}
    return law(C,x,z,path)
