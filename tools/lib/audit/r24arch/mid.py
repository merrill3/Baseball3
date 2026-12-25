# (state.md 506k)   python3 -I mid.py SEASONDIR ..
# Grounders within 15 degrees of the middle: hits by exit speed and direction, MLB and ours.
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
W='events stand launch_speed launch_angle hc_x hc_y spray inplay bunt on_1b outs_when_up'.split(); H=['single','double','triple']
def load(p):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda c:c in W,low_memory=False) for f in sorted(glob.glob(p))],ignore_index=True)
    if 'spray' not in d: d['spray']=np.degrees(np.arctan2(pd.to_numeric(d.hc_x,errors='coerce')-125.42,198.27-pd.to_numeric(d.hc_y,errors='coerce')))
    for c in('launch_speed','launch_angle','spray','inplay','bunt'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    d['hit']=d.events.isin(H)*1.; return d[(d.inplay==1)&(d.bunt!=1)&(d.launch_angle<10)]
with Pool(4) as p: A=p.map(load,['/root/b3-audit/ruled/pitches-%d-*'%y for y in(2024,2025,2026)]+[a+'/pitches-*' for a in sys.argv[1:]])
M,O=pd.concat(A[:3]),pd.concat(A[3:]); c=lambda x:'%.3f (%4.1f%%)'%(x.hit.mean(),0)
print('middle 15 deg: hits, share of these balls: MLB | ours')
for a,b in((0,60),(60,75),(75,85),(85,95),(95,100),(100,105),(105,125)):
    print(a,b,' | '.join('%.3f %4.1f%%'%(y.hit.mean(),100*len(y)/len(x)) for d in(M,O) for x in[d[d.spray.abs()<=15]] for y in[x[x.launch_speed.between(a,b,inclusive='left')]]))
print('all speeds and 95+, by 5 degrees (minus: left field): MLB | ours')
for a in range(-45,45,6): print(a,a+6,' | '.join('%.3f %.3f'%(y.hit.mean(),y[y.launch_speed>=95].hit.mean()) for d in(M,O) for y in[d[d.spray.between(a,a+6,inclusive='left')]]))
