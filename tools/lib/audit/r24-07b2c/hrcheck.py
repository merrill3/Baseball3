# 7b2c: homers a ball at the same speed and launch, MLB and ours: is my table of homers fair?   python3 hrcheck.py OURS.f32 ..
from replay import *
o=ours(*sys.argv[1:]); f=o[o.r==2]; f=f.assign(hr=(f.hit==4)*1.,pp=f.p); m=mlb((2024,2025,2026)); m=m[m.fair&m.la.notna()&m.ev.notna()]; m=m.assign(hr=(m.events=='home_run')*1.,pp=m.p)
print('homers of 100 fair: MLB %s, ours %.2f'%({y:round(100*g.hr.mean(),2) for y,g in m.groupby('y')},100*f.hr.mean()))
VB=[86,95,98,101,104,107,110,125]; KB=[15,20,25,30,35,40,50]; g=lambda d:d.groupby([pd.cut(d.la,KB,right=False),pd.cut(d.ev,VB,right=False)],observed=False).hr
a,b=g(m).mean().unstack(),g(f).mean().unstack(); n=g(m).size().unstack()/len(m)*100; print('MLB homers of 100, by launch and speed\n',(a*100).round(0).to_string()); print('ours less MLB\n',((b-a)*100).round(0).to_string()); print('worth on MLB\'s balls: homers of 100 fair, ours less MLB %.2f'%((b-a)*n).sum().sum()); print('by speed',((b-a)*n).sum().round(3).to_dict()); print('by launch',((b-a)*n).sum(axis=1).round(3).tolist())
D=[-60,-30,-15,0,15,30,60]
for t,d in (('MLB',m),('ours',f)): q=d[(d.ev>=98)&d.la.between(20,40)]; h=np.histogram(q.pp,D)[0]; print(t,'direction of balls at 98 up, 20 to 40 (- one side, + other)',(h/h.sum()*100).round(1),'homers there',[round(100*q.hr[(q.pp>=x)&(q.pp<y)].mean()) for x,y in zip(D,D[1:])])
# our table by speed, launch and direction (|pull side| first), on MLB's balls
c=lambda d:d.groupby([pd.cut(d.la,KB,right=False),pd.cut(d.ev,VB,right=False),pd.cut(d.pp,D)],observed=False).hr
A,B=c(m).mean(),c(f).mean(); N=c(m).size()/len(m)*100; k=A.notna()&B.notna(); print('with direction held: ours less MLB on MLB\'s balls %.2f; on ours %.2f'%(((B-A)*N)[k].sum(),((B-A)*c(f).size()/len(f)*100)[k].sum()))
