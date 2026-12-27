# 7b2f2, 2 (chosen few) and D: doubles up of 100 hits an outfielder has, bases empty, by the batter's sprint speed in thirds (MLB | ours), low and above 14; then for MLB by the fielder's sprint, arm and throwing hand.   python3 -W ignore who.py LOW HIGH
from lib import *; import json,re
Q=[0,26.8,28.0,40]; W={'left line':(-47,-42),'left 38-42':(-42,-38),'left 32-38':(-38,-32),'left gap':(-24,-10),'right gap':(10,24),'right 32-38':(32,38),'right 38-42':(38,42),'right line':(42,47)}
T={}
for t in open('/root/b3-audit/cache/mlbapi_2024.json').read(),open('/root/b3-audit/cache/mlbapi_2025.json').read(),open('/root/b3-audit/cache/mlbapi_2026.json').read():
    for m in re.finditer(r'"id":(\d+),"fullName":"[^"]*"',t):
        k=t.find('"pitchHand":{"code":"',m.end(),m.end()+2500); 
        if k>0: T[int(m.group(1))]=t[k+21]
print('throwing hands known:',len(T))
sp=pd.concat([pd.read_csv('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig').assign(y=y) for y in (2024,2025,2026)]).set_index(['player_id','y']).sprint_speed; arm=pd.concat([pd.read_csv('/root/b3-audit/cache/arm_%d.csv'%y,encoding='utf-8-sig').assign(y=y) for y in (2024,2025,2026)]).drop_duplicates(['player_id','y']).set_index(['player_id','y']).arm_of
for k,n in (('low',sys.argv[1]),('high',sys.argv[2])):
    L=mlb(k); O=ours(n,L); O['w']=O.sp; L['w']=L.p; f=lambda d:d[(d.b==0)&d.h.between(1,3)&(d.pos>=7)&d.v.notna()&((d.la<=20) if k=='high' else True)]; m,o=f(L).copy(),f(O); print('\n'+('launch under 14' if k=='low' else 'launch 14 to 20')+'      MLB slow, middle, fast (balls) | ours | MLB by fielder: slow, fast legs; weak, strong arm; throws R, L (balls)')
    p=m.pos.astype(int); m['f']=np.select([p==7,p==8,p==9],[m.fielder_7,m.fielder_8,m.fielder_9]); m['fs']=sp.reindex(pd.MultiIndex.from_arrays([m.f,m.y])).values; m['fa']=arm.reindex(pd.MultiIndex.from_arrays([m.f,m.y])).values; m['ft']=m.f.map(T)
    for t,(a,b) in W.items():
        x,z=[d[(d.w>=a)&(d.w<b)] for d in (m,o)]; g=lambda d:(100.*(d.h>1)).groupby(pd.cut(d.v,Q,labels=False)).agg(['mean','size']).reindex(range(3)); u,v=g(x),g(z); D2=lambda q:'%3.0f'%(100*(q.h>1).mean()) if len(q)>9 else '  .'
        print('%-12s %3.0f %3.0f %3.0f (%d %d %d) | %3.0f %3.0f %3.0f | %s %s; %s %s; %s %s (%d %d)'%(t,*u['mean'],*u['size'],*v['mean'],D2(x[x.fs<27.7]),D2(x[x.fs>=27.7]),D2(x[x.fa<88]),D2(x[x.fa>=88]),D2(x[x.ft=='R']),D2(x[x.ft=='L']),(x.ft=='R').sum(),(x.ft=='L').sum()))
