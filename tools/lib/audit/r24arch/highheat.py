# Misses on fastballs above the zone: which of a hitter's traits go with them, MLB (state.md 517e).   python3 -I highheat.py
import sys; src=open(''+__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/contactgem.py').read().split("go('MLB'")[0]; exec(src)
R=[]
for y in (2024,2025,2026):
    d,s=season(sorted(glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y))); f=s.pitch_type.isin(FB); t=(s.plate_z-s.sz_bot)/(s.sz_top-s.sz_bot); q=f&(t>1.06)&(s.plate_x.abs()<=.95); z=f&(s.plate_x.abs()<=.83)&t.between(0,1)
    for o in (0,1):
        A=s[(s.odd==o)&q].groupby('batter').miss.agg(['mean','size']); B=s[s.odd!=o].groupby('batter')[['swing_path_tilt','attack_angle','swing_length','bs']].mean(); Z=s[(s.odd!=o)&z].groupby('batter').miss.mean().rename('zone'); r=A.join(B).join(Z).dropna(); r=r[r['size']>=25]; r-=r.mean(); R.append(r)
r=pd.concat(R); X=['zone','swing_path_tilt','attack_angle','swing_length','bs']; M=(r[X]/r[X].std()).values; y=100*r['mean'].values; b=np.linalg.lstsq(M,y,rcond=None)[0]; print(len(r),'misses above the zone, points per SD:',dict(zip(X,b.round(2))),'alone r',{c:round(np.corrcoef(r[c],y)[0,1],2) for c in X})
