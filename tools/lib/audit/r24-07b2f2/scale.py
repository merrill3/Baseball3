# 7b2f2: is the written distance right at the lines? Caught flies an outfielder has: written feet less Statcast's measured distance, by direction; and by park, where low balls by the lines are picked up and how many are doubles up.   python3 -I -W ignore scale.py
import pandas as pd,numpy as np,glob; from multiprocessing import Pool
def one(f): d=pd.read_csv(f,usecols=['events','hc_x','hc_y','hit_distance_sc','launch_angle','hit_location','launch_speed','game_date']); return d[(d.events=='field_out')&d.launch_angle.between(25,45)&(d.hit_location>=7)&(d.game_date<'2026')]
if __name__=='__main__':
    with Pool(4) as P: d=pd.concat(P.map(one,sorted(glob.glob('/root/w/bip/bip-*.csv'))))
    d['p']=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y)); d['far']=2.375*np.hypot(d.hc_x-126,205-d.hc_y); d['g']=d.far-d.hit_distance_sc
    print(d.groupby(pd.cut(d.p,[-60,-46,-42,-38,-30,-15,0,15,30,38,42,46,60])).g.describe(percentiles=[.2,.5,.8]).round(1)); print(d.groupby(pd.cut(d.hit_distance_sc,[0,220,260,300,340,440])).g.median().round(1).to_dict())
    L=pd.read_pickle('/root/w/low.pkl'); M=L[(L.y<2026)&(L.b==0)&(L.h>0)&(L.pos>=7)&(L.la<14)]
    for t,m in (('left line',M[(M.p<=-38)&(M.p>-47)]),('right line',M[(M.p>=38)&(M.p<47)])):
        g=m.groupby('home_team'); a=pd.DataFrame({'n':g.size(),'q20':g.far.quantile(.2),'q50':g.far.median(),'q80':g.far.quantile(.8),'near':100*g.far.apply(lambda x:(x<230).mean()),'dbl':100*g.h.apply(lambda x:(x>1).mean())}).round(0); print('\n'+t+': by park, feet where picked up (20 50 80 %), of 100 nearer than 230 ft, doubles up of 100'); print(a.sort_values('q50').T.to_string())
