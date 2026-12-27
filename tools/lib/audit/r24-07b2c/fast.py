# 7b2c, part 1.1: whose fast chops are they? Fair balls hit down by more than 25 degrees, at 80 mph and up, beside the slower ones and every fair ball; MLB and ours.   python3 fast.py OURS.f32 ..
from lib import *
m=mlb((2024,2025,2026)); m=m[m.fair&m.la.notna()&m.ev.notna()&m.aa.notna()&m.bat_speed.notna()]; m['depth']=m.intercept_ball_minus_batter_pos_y_inches; m['tt']=m.t; o=ours(*sys.argv[1:]); o=o[o.r==2].copy(); o['depth']=o.front; o['tt']=o.t.map(dict(enumerate(T))); 
C=['bat_speed','aa','z','release_speed','depth','ad','ins']
for n,d in (('MLB',m),('ours',o)):
    print(n,'(mean; 10, 50, 90 %)'); s=d.la<-25
    for t,k in (('all fair',d.la>-99),('-10 to 20',d.la.between(-10,20)),('below -25, all',s),('  under 80',s&(d.ev<80)),('  80 to 90',s&d.ev.between(80,90)),('  90 up',s&(d.ev>=90)),('below -40, 80 up',(d.la<-40)&(d.ev>=80))):
        q=d[k]; print('  %-18s %5.2f of 100 |'%(t,100*len(q)/len(d)),' | '.join('%s %.1f; %s'%(c[:7],q[c].mean(),' '.join('%.1f'%x for x in q[c].quantile([.1,.5,.9]))) for c in C[:5]),'| dir %.1f in %.2f'%(q.ad.mean(),q.ins.mean()),'|',' '.join('%s %.0f'%(x,100*(q.tt==x).mean()) for x in T))
# the turn: launch less the bat's climb. Is a fast chop a small turn on a bat going down, or a big one?
for n,d in (('MLB',m),('ours',o)):
    s=d[(d.la<-25)]; print(n,'share of chops by attack angle (from -40 -5 0 5 10 15 40), slow and fast:',*[' '.join('%4.1f'%x for x in np.histogram(q.aa,[-40,-5,0,5,10,15,40])[0]/len(q)*100)+' ;' for q in (s[s.ev<80],s[s.ev>=80])],'every fair ball',' '.join('%4.1f'%x for x in np.histogram(d.aa,[-40,-5,0,5,10,15,40])[0]/len(d)*100))
print('Speed over the most the swing gives (1.2242 bat + .2018 pitch), at each turn (launch less attack), quantiles 5 20 40 60 80 95 %; share')
TB=[-91,-60,-50,-40,-30,-20,-10,0,10,20,30,40,50,60,91]
for n,d in (('MLB',m),('ours',o)):
    d['s']=d.ev/(1.2242*d.bat_speed+.2018*d.release_speed); d['u']=d.la-d.aa
    for a,b in zip(TB,TB[1:]): q=d[(d.u>=a)&(d.u<b)]; print('  %-4s %4d to %3d %5.1f | %s'%(n,a,b,100*len(q)/len(d),' '.join('%.2f'%x for x in q.s.quantile(Q))))
