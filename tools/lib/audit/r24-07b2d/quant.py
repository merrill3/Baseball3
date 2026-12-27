# Distance by quantiles, which the fence can't hide: the low ones never reach it, and a ball 12 ft past it is a homer in both. Ours with no truncation; caught balls read 5 ft up.   python3 quant.py
from lib7d import *
W_=json.load(open('/home/user/Baseball3/docs/overhaul/r24/data/mlb-fences.json'))
T=lambda a,w=6,k=1:' '.join('%*.*f'%(w,k,x) for x in a)
d,N=mlb((2024,2025,2026)); d=d[~d.home_team.eq('COL')&d.la.between(18,42)&(d.ev>=92)&d.dist.notna()&(d.dist>150)].reset_index(drop=True); d=aim(d); n=len(d); d['a']=np.where(d.L>0,d.p,-d.p); d['cf']=[W_['%s %d'%k]['d'][2] for k in zip(d.home_team,d.y)]
S=[fly(d,far=True,Z=draws(n,70+i)) for i in range(6)]
def look(t,k,by,B,lab):
    print(t)
    for u,v in zip(B,B[1:]):
        j=k&d[by].between(u,v,inclusive='left'); q=d[j]; 
        if len(q)<60: continue
        r=np.concatenate([np.where((q.out>0)&(s.r[j]<q.cf+0),s.r5[j],s.r[j]) for s in S]); Q=[.1,.25,.5,.75,.9]; cf=np.tile(q.cf.values,6); m=q.dist.values
        far=' '.join('%5.1f %5.1f |'%(100*(m-q.cf.values>z).mean(),100*(r-cf>z).mean()) for z in (12,25)) if by!='p' and abs(q.a).max()<9 else ''
        print('  %s %5.1f n %5d | MLB at 10 25 50 75 90 %%'%(lab,u,len(q)),T(np.quantile(m,Q)),'| ours less it',T(np.quantile(r,Q)-np.quantile(m,Q)),'| past the fence by 12, 25 ft: MLB ours',far)
c=d.a.abs()<7
if __name__=='__main__':
    look('center within 7, by speed',c,'ev',[92,95,98,101,104,107,110,120],'mph'); look('center, 100 to 107, by launch',c&d.ev.between(100,107),'la',[18,22,26,30,34,38,42],'deg'); look('by direction, 92 to 98, 22 to 38 (short of the fence but at the lines)',d.ev.between(92,98)&d.la.between(22,38),'p',[-45,-38,-30,-20,-10,0,10,20,30,38,45.1],'dir'); look('by direction, 98 to 104',d.ev.between(98,104)&d.la.between(22,38),'p',[-45,-38,-30,-20,-10,0,10,20,30,38,45.1],'dir'); look('by direction, 104 up',(d.ev>=104)&d.la.between(22,38),'p',[-45,-38,-30,-20,-10,0,10,20,30,38,45.1],'dir')
