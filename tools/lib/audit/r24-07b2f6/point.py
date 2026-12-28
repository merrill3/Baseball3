# 7b2f6e (582): is Savant's point on the ball's line, or drawn toward the man? Hits past the infield: feet aside by the search file's own mark (home to where the outfielder had it, its line passing his start) less feet aside by Savant's point and distance, by Savant's feet aside; a point drawn toward him would read plus on every row.   python3 -W ignore point.py ARM-3 [YEARS=2026]
from sec import *
m=mlbplays(); m=m[m.w>0]; m=put(m,[m.sx+7,m.sy-6.5,m.ix+7,m.iy-6.5],m.ft,m.way,1); m=m[m.pos.isin([4,5,6])&(m.ev>=85)&m.hc_x.notna()&m.way.astype(str).str.startswith('Lat')]; m['th']=np.degrees(np.arctan2(m.hc_x-126.,205.-m.hc_y)); m['mk']=m.deep*np.sin(np.radians(m.th-m.ds)); s=np.where(m.way=='Lateral-1B',1,-1); m['f']=s*m.own; m['h']=s*m.mk; m['c']=s*m.cells
print(YR,'feet aside by the mark less by Savant\'s distance | by the point\'s cells less by Savant\'s distance (error); plays')
for t,k in (('got by',m.thru==1),('had',m.thru!=1)):
    for w in ('Lateral-1B','Lateral-3B'):
        r=[]
        for a,b in ((2,6),(6,10),(10,14),(14,18),(18,23),(23,30)):
            x=m[k&(m.way==w)&(m.f>=a)&(m.f<b)]; d=(x.h-x.f).clip(-40,40); c=(x.c-x.f); r.append('%+.1f (%.1f) %+.1f n %d'%(d.median(),1.25*d.std()/max(1,len(d))**.5,c.mean(),len(d)) if len(x)>=60 else '.')
        print('  %-7s %s: %s'%(t,w,' | '.join(r)))
