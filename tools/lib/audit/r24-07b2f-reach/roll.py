# 7b2f (543): soft low balls: how far ours rolls before it stops (our flight clock) beside where MLB's infielders had such balls.   python3 -W ignore roll.py [YEARS=2026]
from lib43 import *
Y=(2026,) if 'YEARS=2026' in sys.argv else (2024,2025); T_=pd.read_pickle('/root/w/time.pkl'); print('clock grid',[len(T_[c]) for c in ('ev','la','r')],T_['ev'],T_['la'],T_['r'])
j=pd.read_pickle('/root/w/j.pkl'); j=j[j.y.isin(Y)&(j.launch_angle<10)].reset_index(drop=True); j=feet(j,[j.sx+7,j.sy-6.5,j.ix+7,j.iy-6.5]); j['thru']=(j.hit==1)&(j.hit_location>=7)
ei=lambda v:np.abs(np.asarray(T_['ev'])-v).argmin(); li=lambda v:np.abs(np.asarray(T_['la'])-v).argmin(); r=np.asarray(T_['r'])
for lo,hi in ((40,50),(50,60),(60,70),(70,80),(80,90)):
    for a,b in ((-60,-30),(-30,-15),(-15,-5),(-5,5)):
        s=j[(j.mph>=lo)&(j.mph<hi)&(j.launch_angle>=a)&(j.launch_angle<b)&~j.thru]; t=T_['t'][ei((lo+hi)/2),li(max((a+b)/2,-45))]; go=t<8.9; far=r[go].max() if go.any() else 0
        print('%d-%d mph, launch %d to %d: MLB had %5d at (10 25 50 75 90 of 100) %s | he started %4.0f | ours rolls %3.0f ft; at 60 80 100 120 ft in %s s | MLB past our end: %2.0f of 100, hits of those %3.0f, of the rest %3.0f'%(lo,hi,a,b,len(s),s4(s.pd.quantile([.1,.25,.5,.75,.9])),s.deep.median(),far,s4([np.interp(v,r,t) for v in (60,80,100,120)],'%5.2f'),100*(s.pd>far).mean(),100*s.hit[s.pd>far].mean() if (s.pd>far).any() else 0,100*s.hit[s.pd<=far].mean()))
