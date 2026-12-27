# 7b2b: where runs and homers come from: value and homers a fair ball, split into the balls we hit (MLB's worth on our mix) and what the field gives for them; then a team-game's sum.   python3 value.py NAME=DIR,DIR ..   (dircheck.py's cells)
from read7b import *
VB=[0,70,80,85,90,95,98,101,104,107,125]; KB=[-90,-20,-5,5,10,15,20,25,30,35,40,50,90]; VAL={'single':.88,'double':1.25,'triple':1.58,'home_run':2.03}
C+=['hc_x','hc_y','spray']
def get(ps):
    with Pool(4) as P: d=pd.concat(P.map(one,ps),ignore_index=True)
    G=2*d.groupby('src').game_pk.nunique().sum(); q=d[(d.inplay==1)&(d.bunt!=1)&d.launch_angle.notna()&d.launch_speed.notna()].copy(); raw=np.where(q.spray.notna(),q.spray,np.degrees(np.arctan2(q.hc_x-126,205-q.hc_y))); q['p']=np.where(q.stand=='R',-raw,raw); q=q[q.p.notna()]; q['hr']=(q.events=='home_run')*100.; q['v']=q.events.map(VAL).fillna(0)*1000.
    q['V']=pd.cut(q.launch_speed,VB,labels=False); q['K']=pd.cut(q.launch_angle,KB,labels=False); q['D']=pd.cut(q.p,[-90,-15,0,15,30,90],labels=False); return q,len(q)/G
f=lambda v:' '.join('%5.1f'%x for x in v)
if __name__=='__main__':
    m,g=get(sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*'))); print('MLB  : value a fair ball %.0f, homers a 100 %.2f, fair balls a team-game %.1f'%(m.v.mean(),m.hr.mean(),g)); k=['V','K','D']; b=m.groupby(k)[['hr','v']].mean(); K0=m.groupby('K').size()/len(m)*100; V0=m[m.K.between(5,9)].groupby('V').size()/len(m)*100
    for a in sys.argv[1:]:
        n,x=a.split('='); q,g=get([p for v in x.split(',') for p in sorted(glob.glob(v+'/pitches-*'))]); s=q.groupby(k)[['hr','v']].agg(['mean','size']); j=s.index.intersection(b.index); w=s.loc[j,('v','size')]; w=w/w.sum(); mv,mh=(b.loc[j,'v']*w).sum(),(b.loc[j,'hr']*w).sum()
        print('%-5s: value %.0f = MLB %+.0f from the balls we hit %+.0f from the field | homers a 100 %.2f = MLB %+.2f balls %+.2f field | fair balls a team-game %.1f'%(n,q.v.mean(),mv-m.v.mean(),q.v.mean()-mv,q.hr.mean(),mh-m.hr.mean(),q.hr.mean()-mh,g))
        fv=(s.loc[j,('v','mean')]-b.loc[j,'v'])*w; print('   share by launch from -90 -20 -5 5 10 15 20 25 30 35 40 50, less MLB',f(q.groupby('K').size()/len(q)*100-K0)); print('   the field\'s value by launch                                     ',f(fv.groupby(level=1).sum())); print('   15 to 40 degrees by speed from 0 70 80 85 90 95 98 101 104 107, less MLB',' '.join('%5.2f'%v for v in q[q.K.between(5,9)].groupby('V').size()/len(q)*100-V0)); print('   the field\'s value there, by speed',f(fv[fv.index.get_level_values(1).isin(range(5,10))].groupby(level=0).sum()))
