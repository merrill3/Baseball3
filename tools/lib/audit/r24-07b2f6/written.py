# 7b2f6 (567), B: how far off are the scorer's written places, where Savant's hit distance says where the ball was caught? Balls infielders and outfielders caught in the air: written distance (2.375 ft a unit from 126, 205, the audit's scale; and the usual 2.495671 from 125.42, 198.27) less Savant's, by distance.   python3 -W ignore written.py
import pandas as pd,numpy as np
b=pd.read_pickle('/root/w/b.pkl'); b=b[b.y.isin((2024,2025))&(b.h==0)&~b.err&b.la.between(12,60)&b.hit_distance_sc.notna()&b.hc_x.notna()&(b.home_team!='COL')].copy()
b['w1']=b.far; b['w2']=2.495671*np.hypot(b.hc_x-125.42,198.27-b.hc_y)
if __name__=="__main__":
  for t,p in (('infielders',(3,4,5,6)),('outfielders',(7,8,9))):
      d=b[b.pos.isin(p)]
      for lo,hi in ((60,90),(90,110),(110,130),(130,150),(150,170),(170,200),(200,250),(250,300),(300,350),(350,400)):
          x=d[(d.hit_distance_sc>=lo)&(d.hit_distance_sc<hi)]
          if len(x)>100: print('%-11s %d to %d ft: n %5d | audit scale %+.1f | usual scale %+.1f (middles; spread %.0f) | liners 12 to 20 deg only %+.1f'%(t,lo,hi,len(x),(x.w1-x.hit_distance_sc).median(),(x.w2-x.hit_distance_sc).median(),(x.w1-x.hit_distance_sc).std(),(x.w1-x.hit_distance_sc)[x.la<20].median()))
