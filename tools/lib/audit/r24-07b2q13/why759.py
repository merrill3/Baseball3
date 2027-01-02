# 7b2q13, written AFTER the candidate's rows were seen: where the misses come from, and the cancelling pair with first and third. Nothing is sized here.   python3 -I -B -W ignore why759.py > out/why.txt
import sys,os,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2q11')
from lib738 import *
M=mlb(); J=ours('joined4'); O=ours('plan759'); M,J,O=[d[d.occ==7].copy() for d in (M,J,O)]; EV=((0,75),(75,85),(85,95),(95,105),(105,130)); pc=lambda s:100*s.mean() if len(s) else float('nan')
se=lambda p,n:(p*(1-p)/max(n,1))**.5
print('1. THE THROW TO FIRST (hits and nowhere in it) and TO SECOND by exit speed, of 100 loaded plays: MLB | joined4 | the candidate: all, its clean plays, its plays with lost time (share of plays)')
for a,b in EV:
    f=lambda d:d[(d.ev>=a)&(d.ev<b)]; m,j,o=f(M),f(J),f(O); c,l=o[o.lost<=0],o[o.lost>0]; t=lambda d:'%4.0f %4.0f'%(pc(d.to.isin((0,1))),pc(d.to==2)); ms=pc((m.to==2)+.56*(m.to==-1)); p,q=c.to.isin((0,1)).mean(),m.to.isin((0,1)).mean(); print('  %3d to %3d: MLB %4.0f %4.0f | %s | all %s, clean %s, lost %s (%.0f) | first, clean less MLB %+.1f errors'%(a,b,pc(m.to.isin((0,1))),ms,t(j),t(o),t(c),t(l),pc(o.lost>0),(p-q)/(se(p,len(c))**2+se(q,len(m))**2)**.5))
print('   in the throw to first: of 100 loaded plays, a hit or nobody thrown to | a first throw to first that got an out'); 
for n,d in (('MLB',M),('joined4',J),('candidate',O),('  clean',O[O.lost<=0])): print('   %-10s %5.1f | %5.1f'%(n,pc(d.to==0),pc((d.to==1)&(d.n>0))))
print('2. WHO HAS THE BALL by exit speed 75 up, of 100: '+' | '.join('%s '%n+' '.join('%s %.0f'%(g,pc(x.grp==g)) for g in ('pitcher','first','second','third','short')) for n,d in (('MLB',M),('joined4',J),('candidate',O)) for x in [d[d.ev>=75]]))
print('3. THE THROW TO SECOND: of 100, two, one, none; by outs; by who (two of 100, plays)')
for u in (0,1):
    for n,d in (('MLB',M),('joined4',J),('candidate',O)):
        x=d[(d.outs==u)&(d.to==2)]; print('  %d out %-10s %4d | %3.0f %3.0f %3.0f | '%(u,n,len(x),pc(x.n>1),pc(x.n==1),pc(x.n==0))+' '.join('%s %.0f (%d)'%(g,pc(y.n>1),len(y)) for g in ('first','second','third','short') for y in [x[x.grp==g]]))
print('4. HOME THEN ANOTHER: of 100 outs at home, both outs together, by who and by exit speed (outs at home)')
for n,d in (('MLB',M[M.to==4]),('joined4',J),('candidate',O)):
    x=d[d.hout]; print('  %-10s %3.0f (%d) | '%(n,pc(x.n>1),len(x))+' '.join('%s %.0f (%d)'%(g,pc(y.n>1),len(y)) for g in ('pitcher','catcher','first','second','third','short') for y in [x[x.grp==g]])+' | '+' '.join('%d up %.0f (%d)'%(a,pc(y.n>1),len(y)) for a,b in ((0,75),(75,95),(95,130)) for y in [x[(x.ev>=a)&(x.ev<b)]]))
# first and third, one out: hits by where the ball goes
C='game_pk at_bat_number home_team on_1b on_2b on_3b outs_when_up events launch_angle game_type hc_x hc_y stand'.split(); b=pd.concat([pd.read_csv(f,usecols=C,low_memory=False,encoding='utf-8-sig') for f in glob.glob('/root/w/bip/bip-*.csv')]).drop_duplicates(['game_pk','at_bat_number']); b=b.merge(pd.read_pickle('/root/w/bunt639.pkl'),on=['game_pk','at_bat_number']); b=b[(b.game_type=='R')&(b.home_team!='COL')&~b.bu&(b.launch_angle<=9)&b.on_1b.notna()&b.on_2b.isna()&b.on_3b.notna()&(b.outs_when_up==1)&b.hc_x.notna()]; b['hit']=b.events.isin(['single','double','triple'])*1; b['spray']=np.degrees(np.arctan2((b.hc_x-126)*2.375,(205-b.hc_y)*2.375))
def l3(a): z=pd.concat([pd.DataFrame(np.fromfile('/root/w/n738/%s-%d.l3'%(a,s),'f4').reshape(-1,18).astype('f8'),columns='outs occ inn diff ev la spray d3 d4 d5 d6 hit park a3 a4 a5 a6 f'.split()) for s in SEEDS]); return z[(z.occ==5)&(z.outs==1)]
Z=[('left of -25',-90,-25),('-25 to -5',-25,-5),('-5 to 15',-5,15),('15 to 32',15,32),('32 to the line',32,90)]; print('5. FIRST AND THIRD, ONE OUT, by the direction of the ball (degrees, + is first\'s side): share of the low balls, hits of 100 of them, and hits there of 100 low balls in all')
for n,d in [('MLB',b)]+[(a,l3(a)) for a in ('joined4','plan759','nohold')]:
    print('  %-8s %4d | '%(n,len(d))+' | '.join('%s %2.0f, %3.0f (%.0f), %4.1f'%(t,pc((d.spray>=lo)&(d.spray<hi)),pc(x.hit),100*se(x.hit.mean(),len(x)),100*x.hit.sum()/len(d)) for t,lo,hi in Z for x in [d[(d.spray>=lo)&(d.spray<hi)]]))
