# 7b2f, 540.1: landmarks in Savant's tracked frame.   python3 -W ignore land.py
import json,glob,numpy as np,pandas as pd,os
r=[]
for f in glob.glob('/root/w/pos/p-*.json'):
    _,y,s,b,h=os.path.basename(f)[:-5].split('-')
    for x in json.load(open(f))['positionData'] or []: r.append((y,s,b,x['pos'],float(x['n']),float(x['avg_norm_start_pos_x']),float(x['avg_norm_start_pos_y'])))
p=pd.DataFrame(r,columns='y s b pos n x yy'.split()); q=p[(p.pos=='1B')&(p.n>=30)]
print('first baseman, positions page, a fielder-season weighted by plays (the bag: x 63.6 y 63.6)')
for b in ('0','1','27'):
    for s in 'RL': k=q[(q.b==b)&(q.s==s)]; x,y=np.average(k.x,weights=k.n),np.average(k.yy,weights=k.n); print('  runners %-2s %s  x %.1f y %.1f  %.1f degrees %.1f ft'%(b,s,x,y,np.degrees(np.arctan2(x,y)),np.hypot(x,y)))
d=pd.DataFrame([(os.path.basename(f)[-6],int(z['pos_id']),z['group_runners_on_cd'],float(z['start_pos_x']),float(z['start_pos_y'])) for f in glob.glob('/root/w/hp/*.json') for z in json.load(open(f))['positionData'] or [] if z['pos_id'] in '3456' and z.get('start_pos_x') not in (None,'')],columns='s pos b x yy'.split())
k=d[(d.pos==3)&(d.b=='1')]; print('first baseman, runner on first only, each plate appearance (10 ft grid), most common spots, %:',(100*k.groupby(['x','yy']).size()/len(k)).sort_values(ascending=False).head(6).round(1).to_dict())
print('the shift rule: each middle infielder stays on his side of second (x 0): plate appearances by x, % (10 ft grid)')
for s in 'RL':
    for pos,n in ((4,'2B'),(6,'SS')): z=d[(d.s==s)&(d.pos==pos)&(d.b=='0')]; v=100*z.x.value_counts(normalize=True).sort_index(); print(' ',s,n,{int(a):round(c,1) for a,c in v.items() if abs(a)<=50 and c>=.05})
