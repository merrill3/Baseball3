# 7b2f6, outside question 9: the tables of q9-facts.md: the tracked point less the written place play by play (whole spreads), outs by the seconds left for his hands with ground outs only, shares and counts, and the infielder's seconds in hand.   python3 -W ignore q9.py [YEARS=2026]
from lib66 import *; from margin import add; from written import b as FLY
P=[.1,.25,.5,.75,.9]; m=mlbplays(); m['wd']=np.hypot(m.wx,m.wy); D=m.des.fillna('').str.lower(); m['grd']=D.str.contains('ground')|D.str.contains('force'); m['line']=D.str.contains(r'lines out|lines into|pops|flies'); m['cell']=np.hypot(m.ix+7,m.iy-6.5)
raw=pd.read_pickle('/root/w/oaa.pkl'); raw=raw[raw.y.isin(YR)]; j=pd.read_pickle('/root/w/j.pkl'); j=j[j.y.isin(YR)]
print(YR,'Savant infield plays %d; not "Back" %d; joined to one search row %d; of them launch under 10, not Denver, %d'%(len(raw),(raw.way!='Back').sum(),len(j),len(m)))
print('1. tracked less written, ft from home, 10 25 50 75 90; third short second first; outs')
for t,k in (('soft flat: 50-80 mph, -30 to 10',(m.ev>=50)&(m.ev<80)&(m.la>=-30)),('  60-70, -30 to -15',(m.ev>=60)&(m.ev<70)&(m.la>=-30)&(m.la<-15)),('  60-70, -15 to -5',(m.ev>=60)&(m.ev<70)&(m.la>=-15)&(m.la<-5)),('  60-70, -5 to 10',(m.ev>=60)&(m.ev<70)&(m.la>=-5)),('80-90, -30 to 10',(m.ev>=80)&(m.ev<90)&(m.la>=-30)),('90 up, -30 to 10',(m.ev>=90)&(m.la>=-30)),('chops under -30, 50-90',(m.ev>=50)&(m.ev<90)&(m.la<-30)),('chops -45 to -30, 50-90',(m.ev>=50)&(m.ev<90)&(m.la>=-45)&(m.la<-30)),('chops under -45, 50-90',(m.ev>=50)&(m.ev<90)&(m.la<-45))):
    for l,o in (('outs, ground',m.out&m.grd),('outs, lined or popped',m.out&m.line&~m.grd),('hits',m.hit>0)):
        x=m[k&o&~m.thru&m.wd.notna()]
        if len(x)>=30: print('  %-34s %-22s n %6d | tracked %s | written %s | tracked less written %s'%(t,l,len(x),f5(wq(x.pd,x.w,P)),f5(wq(x.wd,x.w,P)),f5(wq(x.pd-x.wd,x.w,P),'%+4.0f')))
print('   control, caught in the air (written less Savant hit distance):')
for t,p in (('infielders',(3,4,5,6)),('outfielders',(7,8,9))):
    for a,c in ((60,90),(90,110),(110,130),(130,170),(170,250),(250,400)):
        x=FLY[FLY.pos.isin(p)&(FLY.hit_distance_sc>=a)&(FLY.hit_distance_sc<c)]
        if len(x)>=50: print('   %-11s %3d-%3d ft n %5d | written less hit distance %s'%(t,a,c,len(x),f5(np.percentile(x.w1-x.hit_distance_sc,[10,25,50,75,90]),'%+4.0f')))
LB=np.array([-9,0,.3,.5,.7,.9,1.1,1.3,1.6,2.,9]); print('2. nobody on, third short second: seconds left for hands and feet after he has it, from',LB[:-1])
w=m.copy(); w['pd']=w.wd.clip(20,200); w['t']=tt(np.c_[w.ev,w.la,w.pd]); g=ourplays('g4-3'); g['grd']=True
for t,c,e,a,b in (('flat 50-80',-30,10,50,80),('flat 80-90',-30,10,80,90),('flat 90 up',-30,10,90,130),('chops 50-90',-91,-30,50,90)):
    for n,d in (('point = pick-up',add(m)),('written = pick-up',add(w[w.wd.notna()])),('our game',add(g))):
        x=d[(d.b==0)&(d.la>=c)&(d.la<e)&(d.ev>=a)&(d.ev<b)]; k=np.digitize(x.left,LB)-1; o=x[(x.out==1)&x.grd]
        print('  %-11s %-18s hits of 100 %s | plays %s | ground outs only: seconds left 1 5 10 25 50 75 90 %s; under .5 s %d, under .7 s %d of %d'%(t,n,f5([wm(x.h[k==i],x.w[k==i]) if (k==i).sum()>=30 else np.nan for i in range(10)]),f5([(k==i).sum() for i in range(10)],'%5d'),f5(wq(o.left,o.w,[.01,.05,.1,.25,.5,.75,.9]),'%.2f'),(o.left<.5).sum(),(o.left<.7).sum(),len(o)))
