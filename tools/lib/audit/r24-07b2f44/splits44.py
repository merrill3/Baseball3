# 7b2f44 (713): the way back from the splits: the middle at each distance, and what one ft/s more of sprint speed adds. Writes /root/w/split44.json.   python3 -I -W ignore splits44.py
import pandas as pd,numpy as np,json,re; W='/root/w/'; d=pd.read_csv(W+'g44/splits.csv',encoding='utf-8-sig'); C=[c for c in d.columns if re.match(r'seconds_since_hit_\d+$',c)]; ft=[int(c[-3:]) for c in C]; s=pd.read_csv(W+'sprint-2025.csv',encoding='utf-8-sig')
k='player_id' if 'player_id' in d else 'runner_id'; d=d.merge(s[['player_id','sprint_speed']].rename(columns={'player_id':k}),on=k,suffixes=('_','')); v=d.sprint_speed; at=float(v.median()); T=[];V=[]
for c in C: b=np.polyfit(v-at,d[c],1); T.append(round(float(b[1]),3)); V.append(round(float(b[0]),4))
print(len(d),'batters, sprint speed',at); print('\n'.join('%d ft: %.2f s (10th %.2f, 90th %.2f), a ft/s more %+.3f'%(f,t,d[c].quantile(.1),d[c].quantile(.9),b) for f,t,b,c in zip(ft,T,V,C) if f in (5,10,15,20,30,45,60,90)))
json.dump(dict(ft=ft,t=T,v=V,at=at),open(W+'split44.json','w'))
