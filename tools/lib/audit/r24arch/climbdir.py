# MLB's mean bat climb (attack_angle) by launch band and where the ball landed (toward pull), 93 to 103 mph: for sideturn.js's own check of 545
import glob,json,numpy as np,pandas as pd
C=['stand','launch_speed','launch_angle','hc_x','hc_y','attack_angle','home_team','game_date']
d=pd.concat([pd.read_csv(f,usecols=C,low_memory=False) for f in glob.glob('/root/w/bip/bip-202[45]*.csv')]); d=d[d.launch_speed.between(93,103)&d.launch_angle.between(10,40)&d.attack_angle.notna()&d.hc_x.notna()&(d.home_team!='COL')]
raw=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y)); d['p']=np.where(d.stand=='R',-raw,raw); out={}
for lo,hi,mid in ((10,14,12),(14,18,16),(18,22,20),(22,26,24),(26,30,28),(30,35,32.5),(35,40,37.5)):
    q=d[(d.launch_angle>=lo)&(d.launch_angle<hi)]; row=[round(float(q[(q.p>=a)&(q.p<a+10)].attack_angle.mean()),1) for a in range(-45,45,10)]; out[str(mid)]=row; print(mid,row,len(q))
json.dump(out,open('climbdir.json','w'))
