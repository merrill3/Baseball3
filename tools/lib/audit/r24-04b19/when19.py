# When and where MLB's slow swings come: by place, strikes and the bat's depth, half swings (under 50 mph) dropped.   python3 when19.py   after prep19.py; reads mlbsw.pkl, writes mlb50.pkl, which slowfit19.py reads
import pandas as pd,numpy as np; pd.set_option('display.width',250); pd.set_option('display.max_columns',40)
d=pd.read_pickle('/root/b3-audit/mlbsw.pkl'); bu=(d.bat_speed<30)&(d.swing_length<3); print('bunts put in play and unflagged: %d; by event'%bu.sum(), d.events[bu].value_counts().head(6).to_dict())
d=d[d.bat_speed.notna()&(d.n>=200)&~bu]; N=len(d); d=d[d.bat_speed>=50].copy(); d['b']=d.bat_speed-d.groupby(['y','batter']).bat_speed.transform('median'); print('under 50 mph %.2f %%'%(100-100*len(d)/N))
print('own percentiles 1 5 10 25 75 90 99',np.percentile(d.b,[1,5,10,25,75,90,99]).round(1),'8+ %.2f 12+ %.2f 16+ %.2f'%tuple(100*(d.b<-x).mean() for x in (8,12,16)),'sd %.2f'%d.b.std())
d['sl']=d.b<-8; d['fast']=d.pitch_type.isin(['FF','SI','FC']); d['two']=d.strikes==2; ox=(d.plate_x.abs()-.83).clip(lower=0); oz=np.maximum(-d.h*2,(d.h-1)*2).clip(lower=0)
p=lambda s:(100*s.sl.mean()).round(1).to_dict()
C=[-1,0,.25,.5,1,9]; print('off',p(d.groupby(pd.cut(d.off,C)))); print('off,first two strikes no/yes',(100*d.groupby(['two',pd.cut(d.off,C)]).sl.mean()).round(1).unstack().to_string()); print((100*d.groupby(['fast',pd.cut(d.off,C)]).sl.mean()).round(1).unstack().to_string()); print('strikes',p(d.groupby('strikes')))
print('mean b by off',d.groupby(pd.cut(d.off,C)).b.mean().round(2).to_dict(),'\nmedian',d.groupby(pd.cut(d.off,C)).b.median().round(2).to_dict())
H=pd.cut(d.h,[-9,-.5,-.25,0,.33,.67,1,1.25,9],labels='-.5 -.25 0 .33 .67 1 1.25 up'.split()); I=pd.cut(d.ins,[-9,-1.33,-1.08,-.83,-.28,.28,.83,1.08,1.33,9],labels='far out-.5 out-.25 outer mid inner in.25 in.5 farin'.split())
for f in (True,False): t=d[d.fast==f]; print('\n8+ under,','fast' if f else 'slow','; rows height, columns outside to inside'); print((100*t.groupby([H[t.index],I[t.index]],observed=True).sl.mean()).round(0).unstack().to_string())
# timing: attack direction and depth less the usual at the same type and place
key=[d.pitch_type.astype(str),H.astype(str),I.astype(str),d.stand]
d['late']=d.attack_direction*np.where(d.stand=='R',1,-1); print('\nattack direction sign: corr with pulled?',d.groupby('stand').attack_direction.mean().to_dict())
d['dy']=d.iy-d.groupby(key).iy.transform('mean')
for f in (True,False): t=d[d.fast==f]; q=pd.cut(t.dy,[-99,-15,-10,-6,-3,0,3,6,10,15,99]); g=t.groupby(q); print('\ndepth of the bat less usual, in,','fast' if f else 'slow'); print(pd.DataFrame(dict(share=100*g.size()/len(t),sl=100*g.sl.mean(),b=g.b.mean(),miss=100*g.whiff.mean(),off=g.off.mean())).round(1).T.to_string())
d.to_pickle('/root/b3-audit/mlb50.pkl')
