# 7b2f20 (688): the read.   python3 -I -W ignore read20.py ARM ..   (MLB with its years, then the arms; e: one error, the larger of counting and the years' spread over root n)
import os,sys; H=os.path.dirname(os.path.abspath(sys.argv[0])); sys.path.insert(0,H+'/../r24-07b2f19'); from lib19 import *
AR=sys.argv[1:]; MA=['','P','C','1B','2B','3B','SS','OF']
def full():
    p='/root/w/mlb20.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    L=[]; C='launch_angle launch_speed hit_location des home_team game_year events hc_x hc_y batter game_pk at_bat_number'.split()
    for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
        d=pd.read_csv(f,encoding='utf-8-sig',usecols=C); d=d[~d.des.fillna('').str.lower().str.contains('bunt')&(d.home_team!='COL')&(d.events!='home_run')&(d.launch_angle<10)&d.launch_speed.notna()].drop_duplicates(['game_pk','at_bat_number'])
        L.append(pd.DataFrame(dict(ev=d.launch_speed,la=d.launch_angle,man=d.hit_location.fillna(0).astype(int),r=np.hypot((d.hc_x-126)*2.375,(205-d.hc_y)*2.375),y=d.game_year,hit=d.events.isin(['single','double','triple']),err=d.events.eq('field_error'),dp=d.events.isin(['grounded_into_double_play','double_play']),bat=d.batter)))
    m=pd.concat(L,ignore_index=True); t=pd.concat([pd.read_csv('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig')[['player_id','hp_to_1b','sprint_speed']].assign(y=y) for y in YRS]).drop_duplicates(['player_id','y'])
    m=m.merge(t,left_on=['bat','y'],right_on=['player_id','y'],how='left').rename(columns={'hp_to_1b':'sec','sprint_speed':'v'}); m.to_pickle(p); return m
def our(a):
    o=ours(a); o['man']=o.who.astype(int)+1; o['err']=o.code==7; o['dp']=o.code==5; o['sec']=o.h2f; o['r']=np.where(o.inf>=0,np.hypot(o.mx,o.my),np.where(o.oy!=0,np.hypot(o.ox,o.oy),np.nan)); return o
D=[('MLB',full())]+[(a,our(a)) for a in AR]
for _,d in D: d['m']=np.minimum(d.man,7); d['he']=d.hit|d.err; d['one']=True; d['chop']=(d.la<-15); d['s']=np.digitize(d.ev,[40,50,60])
def rate(d,num,den,k=100):
    ys=sorted(d.y.unique()); q=[k*(num&den&(d.y==y)).sum()/max(1,(den&(d.y==y)).sum()) for y in ys]; n=den.sum(); p=(num&den).sum()/max(1,n); return k*p,max(k*np.sqrt(p*(1-p)/max(1,n)),np.std(q,ddof=1)/np.sqrt(len(q))),q
def line(name,f,k=100,w=1):
    o=[]
    for nm,d in D:
        num,den=f(d); v,e,q=rate(d,num,den,k); o.append('%.*f%s'%(w,v,' (%s; %.*f)'%(' '.join('%.*f'%(w,x) for x in q),w,e) if nm=='MLB' else ' (%.*f)'%(w,e)))
    print(' %-26s '%name+' | '.join(o))
print('MLB (years; e) | '+' | '.join(AR))
Q=[10,50,90]; print('1. PICKED UP, feet, 10 50 90; ours: end untouched, median')
for lo,hi,b in ((-91,-65.5,'-66 up'),(-65.5,-50.5,'-65:-51'),(-50.5,-35.5,'-50:-36')):
    for s,sn in enumerate(('<40','40','50','60')):
        o=[]
        for nm,d in D:
            x=d[(d.la>lo)&(d.la<=hi)&(d.s==s)&(d.ev<70)&(d.man>0)&d.r.notna()]
            o.append('-' if len(x)<30 else ' '.join('%.0f'%z for z in np.percentile(x.r,Q))+(' (%s) n %d'%(' '.join('%.0f'%x.r[x.y==y].median() for y in YRS),len(x)) if nm=='MLB' else ' end %.0f'%x.end.median()))
        print(' %-8s%-4s'%(b,sn)+' | '.join(o))
print('2. WHO, of 100 balls under 50, 50 to 60, and all under 60')
for nm2,g in (('<50',lambda d:d.ev<50),('50',lambda d:(d.ev>=50)&(d.ev<60)),('<60',lambda d:d.ev<60)):
    for m in (1,2,3,5): line(MA[m]+' '+nm2,lambda d:(d.m==m,g(d)&(d.man>0)))
print(' of 1,000 low balls'); sc=lambda d:d.chop&(d.ev<75)
for m in range(1,7): line('soft chops '+MA[m],lambda d:(sc(d)&(d.m==m),d.one),1000)
line('P and C within 30 ft',lambda d:((d.m<=2)&(d.m>0)&(d.r<30),d.one),1000)
print('3. HITS AND ERRORS of 100 by man'); 
for m in (1,2,3,5):
    for nm2,g in (('<50',lambda d:d.ev<50),('<60',lambda d:d.ev<60),('soft chops',sc)): line(MA[m]+' '+nm2,lambda d:(d.he,g(d)&(d.m==m)))
line('C errors <60',lambda d:(d.err,(d.ev<60)&(d.m==2))); line('all <50',lambda d:(d.he,d.ev<50)); line('all <60',lambda d:(d.he,d.ev<60)); line('all steep (-51) <70',lambda d:(d.he,(d.la<=-50.5)&(d.ev<70)))
print(' slope: hits and errors of 100 for a second more of the batter (error)')
for nm2,g in (('P C <60',lambda d:(d.m.isin([1,2]))&(d.ev<60)),('1B 3B soft chops',lambda d:sc(d)&d.m.isin([3,5])),('infield chops <70',lambda d:d.chop&(d.ev<70)&d.m.between(1,6))):
    o=[]
    for _,d in D:
        x=d[g(d)&d.sec.notna()&(d.sec>0)]; X=x.sec-x.sec.mean(); y=100*x.he; b=(X*y).sum()/(X**2).sum(); e=np.sqrt((((y-y.mean()-b*X)**2)*X**2).sum())/(X**2).sum(); o.append('%.0f (%.0f)'%(b,e))
    print('  %-20s '%nm2+' | '.join(o))
print('4. GUARDS: launch over -35'); fl=lambda d:d.la>-35.5
for t0,t1 in ((0,50),(50,70),(70,130)):
    print('  feet had, %d to %d: '%(t0,t1)+' | '.join('%.1f'%d.r[fl(d)&(d.ev>=t0)&(d.ev<t1)&(d.man>0)].median() for _,d in D))
line('hits',lambda d:(d.hit,fl(d)))
for m in range(1,8): line('has it '+MA[m],lambda d:(d.m==m,fl(d)&(d.man>0)))
KI=(('soft chop',sc),('hard chop',lambda d:d.chop&(d.ev>=75)),('soft',lambda d:~d.chop&(d.ev<85)),('hard',lambda d:~d.chop&(d.ev>=85)))
for k,g in KI: line('P '+k+': touched/1000',lambda d:(g(d)&(d.m==1),d.one),1000); line('P '+k+': h+e/100',lambda d:(d.he,g(d)&(d.m==1)))
ih=lambda d:d.hit&d.m.between(1,6); line('infield hits /1000 low',lambda d:(ih(d),d.one),1000)
for a,b in ((20,26),(26,27.5),(27.5,29),(29,32)): line('  sprint %.1f-%.1f'%(a,b),lambda d:(ih(d),(d.v>=a)&(d.v<b)),1000)
line('hits /1000 low',lambda d:(d.hit,d.one),1000); line('double plays /1000 low',lambda d:(d.dp,d.one),1000)
