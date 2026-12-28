# 7b2g1 part 1.6: the floor. MLB's own bats (all touched balls the reading has) sent through our direction rule: how far off do low balls, high balls and hard flies land with nothing wrong in the bat? And MLB's spread of direction taken apart.   python3 -W ignore floor46.py
from sim46 import *
m=pd.read_pickle('/root/w/m.pkl'); m=m[m.y<2026]; m=m.assign(front=m.intercept_ball_minus_batter_pos_y_inches,k=m.pitch_type.map(KM)); m=m[m.ad.notna()&m.aa.notna()&m.la.notna()&m.front.notna()&m.k.notna()&m.bat_speed.notna()&m.ev.notna()&(m.ad.abs()<60)&(m.bat_speed>45)].reset_index(drop=True)
m.to_pickle('/root/w/m46.pkl') if 0 else None
lo=pd.read_pickle('/root/w/lowc.pkl'); lo=lo[lo.y.isin((2024,2025))&(lo.la<10)]; H=lambda v,b:np.histogram(np.clip(v,b[0]+.01,b[-1]-.01),b)[0].astype(float); tv=lambda a,b:50*np.abs(a/a.sum()-b/b.sum()).sum(); D6=np.arange(-48,49,6.); A6=np.arange(-45,46,15.)
def say(n,ad,u=None):
    p=land(ad,m.ins.values,m.la.values,m.aa.values,m.ev.values,m.bat_speed.values,m.release_speed.values,m.R.values); f=np.abs(p)<=45; g=f&(m.la<10); z=f&(m.la>=10); hf=f&(m.ev>=98)&m.la.between(18,36); t=m[m.fair&(m.la>=10)].p.dropna()
    print('%-32s fair of touched in front %.1f (MLB %.1f) | low balls wrong R %.1f L %.1f | air by direction %.2f | hard flies past 30 opposite %.1f'%(n,100*f.mean(),100*m.fair.mean(),*[tv(H(p[g&(m.R==R)],D6),H(lo[lo.R==R].Q,D6)) for R in (True,False)],tv(H(p[z],A6),H(t,A6)),100*(p[hf]<-30).mean()))
    print('   steps less MLB R %s\n                  L %s'%tuple(T(1000*(H(p[g&(m.R==R)],D6)/(g&(m.R==R)).sum()-H(lo[lo.R==R].Q,D6)/(lo.R==R).sum()),'%+4.0f') for R in (True,False)))
say("MLB's bats as read",m.ad.values)
c=m[m.fair]; print('\nspread of direction, fair, by kind: all, hitters, swings | front swings | rest given front')
for R in (True,False):
    for k in range(6):
        e=S(c,R); e=e[e.k==k]; g=e.groupby(['batter','y']); n=g.ad.transform('size'); w=n>=30; A=(e.ad-g.ad.transform('mean'))[w]*np.sqrt(n[w]/(n[w]-1)); F=(e.front-g.front.transform('mean'))[w]*np.sqrt(n[w]/(n[w]-1)); b=np.polyfit(F,A,1); print('  %s %-9s %.1f | %.1f swings, front %.1f, slope %.2f, rest %.1f | slope by thirds of front %s'%('RL'[not R],KD[k],e.ad.std(),A.std(),F.std(),b[0],(A-np.polyval(b,F)).std(),T([np.polyfit(F[z],A[z],1)[0] for z in (F<-3,F.between(-3,3),F>3)],'%.2f')))
