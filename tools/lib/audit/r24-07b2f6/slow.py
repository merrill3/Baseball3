# 7b2f6b (573), 2 and 3: slow rollers coming in, by the batter's sprint fifth: where met, seconds to spare; and MLB's seconds left for hands on ground outs by the way he moved (Savant's word), beside ours.   python3 -W ignore slow.py ARM-3 [YEARS=2026]
import pandas as pd; _r=pd.read_pickle; pd.read_pickle=lambda p,*a,**k:_r('/root/w/jback.pkl' if p=='/root/w/j.pkl' else p,*a,**k)   # with "Back"
import lib66; from lib66 import *; from margin import add; P=[.1,.25,.5,.75,.9]
m=mlbplays(); g=ourplays(ARM[0]); D=m.des.fillna('').str.lower(); m['grd']=D.str.contains('ground')|D.str.contains('force'); g['grd']=True
a=g['in']; s=(g.feet if 'feet' in g else 0)
def way(d):   # ours named as Savant names MLB's: by the angle of his run from straight home (cut angles read off MLB's own plays)
    x0,y0=d.deep*np.sin(np.radians(d.ds)),d.deep*np.cos(np.radians(d.ds)); x1,y1=d.pd*np.sin(np.radians(d.dp)),d.pd*np.cos(np.radians(d.dp)); u=np.degrees(np.arctan2(x1-x0,y1-y0))-np.degrees(np.arctan2(-x0,-y0)); return (u+180)%360-180
m['u'],g['u']=way(m),way(g); B=m[(m.ran>=20)]; print(YR,'angle of the run from straight home (+ is to his left), 10 25 50 75 90 by Savant\'s word:',{w:f5(np.percentile(q.u,[10,25,50,75,90])) for w,q in B.groupby('way')})
name=lambda u:np.where(u.abs()<=45,'In',np.where(u.abs()>=135,'Back',np.where(u<0,'Lateral-1B','Lateral-3B'))); 
agree=(name(B.u)==B.way).mean(); alt=(np.where(B.u.abs()<=45,'In',np.where(B.u.abs()>=135,'Back',np.where(B.u<0,'Lateral-3B','Lateral-1B')))==B.way).mean(); print('  quarters agree with his word %.2f, sides swapped %.2f'%(agree,alt))
if alt>agree: name=lambda u:np.where(u.abs()<=45,'In',np.where(u.abs()>=135,'Back',np.where(u<0,'Lateral-3B','Lateral-1B')))
m['w2'],g['w2']=name(m.u),name(g.u)
v=m.v.quantile([.2,.4,.6,.8]).values; print('2. slow rollers, 50 to 63 mph, all under 10 degrees, third short second first, nobody lying; batter fifths cut at %s ft/s'%f5(v,'%.1f'))
for t,k in (('coming in, all launches',lambda d:d.w2=='In'),('coming in, -30 to 10',lambda d:(d.w2=='In')&(d.la>=-30)),('coming in, under -30',lambda d:(d.w2=='In')&(d.la<-30))):
    for n,d in (('MLB',m),('ours',g)):
        x=d[(d.ev>=50)&(d.ev<63)&~d.thru&k(d)&d.v.notna()]; q=np.digitize(x.v,v)
        c=x.pos*100+np.digitize(x.la,[-60,-45,-30,-15,0])*10+np.digitize(x.ev,[56]); e=x.pd-x.assign(c=c,z=x.pd*x.w).groupby('c').z.transform('sum')/x.assign(c=c).groupby('c').w.transform('sum'); h=x.spare-x.assign(c=c,z=x.spare*x.w).groupby('c').z.transform('sum')/x.assign(c=c).groupby('c').w.transform('sum')
        for i in range(5): z=q==i; print('  %-24s %-4s fifth %d n %5d | met %s | to spare %s | against its own cell: %+.1f ft (%.1f), %+.2f s (%.2f) | hits %.0f'%(t,n,i+1,z.sum(),f5(wq(x.pd[z],x.w[z],P)),f5(wq(x.spare[z],x.w[z],P),'%.2f'),wm(e[z],x.w[z]),e[z].std()/z.sum()**.5,wm(h[z],x.w[z]),h[z].std()/z.sum()**.5,100*wm(x.hit[z]>0,x.w[z])))
print('3. seconds left for hands on ground outs, nobody on, 1 5 10 25 50 75 90; third short second')
A,G=add(m),add(g)
for lo,hi,l0,l1 in ((50,80,-30,10),(80,130,-30,10),(50,90,-91,-30)):
    for w in ('In','Lateral-1B','Lateral-3B','Back'):
        for r0,r1 in ((0,15),(15,25),(25,40)):
            for n,d in (('MLB',A),('ours',G)):
                x=d[(d.b==0)&(d.ev>=lo)&(d.ev<hi)&(d.la>=l0)&(d.la<l1)&(d.w2==w)&(d.ran>=r0)&(d.ran<r1)&(d.err==0)&d.grd]; o=x[x.out==1]
                if len(o)>=60: print('  %d-%d mph %d to %d %-10s ran %2d-%2d %-4s n %5d | %s | outs of 100 at .5-.8 s %.0f, .8-1.1 %.0f'%(lo,hi,l0,l1,w,r0,r1,n,len(o),f5(wq(o.left,o.w,[.01,.05,.1,.25,.5,.75,.9]),'%5.2f'),*[100*wm(x.out[z]==1,x.w[z]) if z.sum()>=30 else np.nan for z in ((x.left>=.5)&(x.left<.8),(x.left>=.8)&(x.left<1.1))]))
