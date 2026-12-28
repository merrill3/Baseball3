# 7b2f (543): where MLB's infielders stand (Savant's positioning page, fielder-seasons weighted by plays; shaded or not together), by batter's side and runners, two ways: the page's averages, and the starts of the plays charged to him (oaa, nobody weighted); beside BALL.spots.   python3 -W ignore spots43.py
import json,glob,numpy as np,pandas as pd,os
r=[]
for f in glob.glob('/root/w/pos/p-*.json'):
    _,y,s,b,h=os.path.basename(f)[:-5].split('-')
    for x in json.load(open(f))['positionData'] or []: r.append((int(y),s,b,x['pos'],float(x['n']),float(x['avg_norm_start_pos_x']),float(x['avg_norm_start_pos_y'])))
p=pd.DataFrame(r,columns='y s b pos n x yy'.split()); p=p[p.pos.isin(['1B','2B','3B','SS'])]
O={'0':{'L':{'1B':(124.6,37.89),'2B':(148,19.59),'3B':(124,-24.12),'SS':(152.9,-4.72)},'R':{'1B':(113.6,29.62),'2B':(153,10),'3B':(122.1,-36.63),'SS':(148.2,-18.51)}},'1':{'L':{'1B':(89.3,40.99),'2B':(143.4,19.87),'3B':(121.6,-24.14),'SS':(149.8,-4.39)},'R':{'1B':(87.8,40.56),'2B':(149.1,10),'3B':(119,-36.68),'SS':(144.9,-17.54)}},'27':{'L':{'1B':(116.5,37.92),'2B':(142.7,19.23),'3B':(109.9,-30.44),'SS':(146.7,-4.9)},'R':{'1B':(108.1,30.5),'2B':(146.5,10),'3B':(116.7,-36.66),'SS':(143.1,-18.01)}}}
for b in ('0','1','27'):
    for s in 'RL':
        for q in ('3B','SS','2B','1B'):
            t=''
            for Y in ((2024,2025),(2026,)): k=p[(p.b==b)&(p.s==s)&(p.pos==q)&p.y.isin(Y)]; x,y=np.average(k.x,weights=k.n),np.average(k.yy,weights=k.n); t+=' | %s %.1f ft %.2f deg (%d)'%(Y[0],np.hypot(x,y),np.degrees(np.arctan2(x,y)),k.n.sum())
            print('runners %-2s %s %s%s | ours %.1f %.2f'%(b,s,q,t,*O[b][s][q]))
