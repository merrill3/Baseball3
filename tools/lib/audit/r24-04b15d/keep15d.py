# Share of hit balls in play by launch: MLB seen, MLB's own bats through the rule and the lines (chance left out), ours; and what of the caught fouls.   SCR=.. RULE=.. python3 keep15d.py FIT.json ARM-SEED
from sim15d import *; from dir15d import con; from math import erf
d=con(); R=json.load(open(os.environ['RULE'])); E=[-91,-40,-30,-20,-10,0,10,20,30,40,50,60,91]; u=np.clip(d.u.values,-70,70); l=d.launch_angle.values; f=d.fair.values
top=1.23*d.bat_speed.values+.23*d.release_speed.values; mid=R['A']+R['gl']*u-R['gq']*u*abs(u)/1000+R['B0']*d.a.values+R['inn']*d.inn.values
c=C.rows(); p=d0p(dict(P0)); p.update(json.load(open(sys.argv[1]))); o=play(prep(c),p,R)
k=np.digitize(l,E)-1; kk=np.digitize(np.clip(o['el'],-90,90),E)-1; n=lambda w,k:np.bincount(k,w,12)
s=(R['s0']+R['sl']*u*u/1000); v=np.vectorize(erf); keep=lambda s:.5*(v((45-mid)/s/2**.5)-v((-45-mid)/s/2**.5))
print('launch from          ',' '.join('%5d'%x for x in E[:-1])); P=lambda t,x:print('%-22s'%t,' '.join('%5.1f'%y for y in x))
P('MLB in play (tracked)',100*n(f*1.,k)/n(np.ones(len(d)),k)); P('MLB bats, the rule',100*n(keep(s*(1+R['kk']*.05)),k)/n(np.ones(len(d)),k)); P('ours, lines only',100*n(1-o['line'],kk)/n(1.*np.ones(len(kk)),kk)); P('ours',100*n(o['fair'],kk)/n(np.ones(len(kk)),kk))
P('u: MLB',[u[k==i].mean() for i in range(12)]); P('u: ours',[o['rel'][kk==i].mean() for i in range(12)]); P('bat dir: MLB',[d.a.values[k==i].mean() for i in range(12)]); P('bat dir: ours',[o['bd'][kk==i].mean() for i in range(12)]); P('exit of fouls MLB',[d.launch_speed.values[(k==i)&~f].mean() for i in range(12)])
P('share of hit, MLB',100*n(np.ones(len(d)),k)/len(d)); P('share of hit, ours',100*n(np.ones(len(kk)),kk)/len(kk))
y=pd.read_pickle(S+'/m/sw.pkl'); y=y[(y.inplay==1)&y.launch_angle.notna()]; a=abs(np.degrees(np.arctan2(y.hc_x-126.,205.-y.hc_y))); b=np.fromfile(f'{S}/pit/{sys.argv[2]}.bip','<f4').reshape(-1,17)
for t,q,l_ in(('MLB',a.values,y.launch_angle.values),(sys.argv[2],abs(b[:,3]),b[:,1])): m=q>=45; print('%-8s caught or played past the line, %% of balls in play %.2f, of them at 50+ %.2f | fair balls at 50+ %.2f | all %.2f'%(t,100*m.mean(),100*(m&(l_>=50)).mean(),100*(l_[~m]>=50).mean(),100*(l_>=50).mean()))
