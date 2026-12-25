# How far MLB's balls carry, by year: exit speed, launch, side of the field, warm and cold months (state.md 510).   python3 -I carry.py
import pandas as pd,numpy as np,glob; from multiprocessing import Pool
W='game_date stand inplay home_team launch_speed launch_angle hc_x hc_y hit_distance_sc'.split()
def load(p): d=pd.read_csv(p,sep='\t',usecols=W,low_memory=False); d[W[4:]]=d[W[4:]].apply(pd.to_numeric,errors='coerce').astype(float); d['inplay']=pd.to_numeric(d.inplay,errors='coerce'); return d[(d.inplay==1)&d.launch_speed.between(88,112)&d.launch_angle.between(20,40)&(d.home_team!='COL')].dropna()
with Pool(4) as p: d=pd.concat(p.map(load,sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*'))))
d['y']=d.game_date.str[:4]; d['mo']=d.game_date.str[5:7].astype(int); g=np.degrees(np.arctan2(d.hc_x-126.,205.-d.hc_y)); d['p']=np.where(d.stand=='L',g,-g); v,l=d.launch_speed-100,(d.launch_angle-28)/10
X=np.column_stack([np.ones(len(d)),v,l,l*l,v*l,v*v]+[(d.p.between(a,b)).astype(float) for a,b in((-60,-30),(-30,-15),(15,30),(30,60))]+[(d.y=='2025')*1.,(d.y=='2026')*1.,d.mo.le(4)*1.,d.mo.between(6,8)*1.])
b,*_=np.linalg.lstsq(X,d.hit_distance_sc,rcond=None); e=d.hit_distance_sc-X@b; se=e.std()*np.sqrt(np.diag(np.linalg.inv(X.T@X)))
for n,x,s in zip('100 mph at 28, center, 2024, May or September|a mph more|10 degrees higher|squared|mph x launch|mph squared|other side past 30|other side 15 to 30|pull 15 to 30|pull past 30|2025|2026|March and April|June to August'.split('|'),b,se): print('%-46s %7.2f +- %.2f'%(n,x,s))
print('balls',len(d),'left-over spread %.1f ft'%e.std())
# the same balls by exit speed and launch and side, for ours beside it (carry.js)
import json; o=[]
for a in range(90,112,4):
    for c in range(20,40,5):
        for n,u,w in(('other',-60,-15),('center',-15,15),('pull',15,60)):
            x=d[(d.launch_speed>=a)&(d.launch_speed<a+4)&(d.launch_angle>=c)&(d.launch_angle<c+5)&(d.p>=u)&(d.p<w)]
            if len(x)>=80: o.append([a,c,n,len(x),x.launch_speed.mean(),x.launch_angle.mean(),x.p.mean(),x.hit_distance_sc.mean(),x.hit_distance_sc.std()])
json.dump(o,open(__import__('os').environ.get('OUT','/tmp/carry.json'),'w'))
