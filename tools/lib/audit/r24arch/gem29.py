# The architect's test of outside answer 29 (second or first) on MLB's own plays, 2024 to 2026. Counts only: no play's words, no names.
# python3 -I -W ignore tools/lib/audit/r24arch/gem29.py   (needs the caches of ../r24-07b2f27/lib27.py)
import os,sys; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'../r24-07b2f27')); from lib27 import *
m=mlb27(); L=[]; Q={(y,int(r['player_id'])):float(r['sprint_speed']) for y in Y for r in csv.DictReader(open(W+'sprint-%d.csv'%y,encoding='utf-8-sig')) if r['sprint_speed']}
for f in sorted(glob.glob(W+'bip/bip-*.csv')):
    d=pd.read_csv(f,encoding='utf-8-sig',usecols='launch_angle launch_speed des home_team game_year batter balls strikes game_pk at_bat_number'.split()); s=d.des.fillna(''); d=d[d.launch_angle.notna()&d.launch_speed.notna()&(d.launch_angle<10)&~s.str.lower().str.contains('bunt')&(d.home_team!='COL')]
    L.append(pd.DataFrame(dict(gp=d.game_pk,ab=d.at_bat_number,ev3=d.launch_speed,full=(d.balls==3)&(d.strikes==2),bs=[Q.get((a,b),np.nan) for a,b in zip(d.game_year,d.batter)])))
x=pd.concat(L,ignore_index=True).drop_duplicates(['gp','ab'],keep='last').reset_index(drop=True).drop(columns=['gp','ab']); assert len(x)==len(m) and (x.ev3==m.ev).all(); m=m.join(x)
d=m[(m.bases==1)&(m.outs<2)&m.end.between(3,6)].copy(); print('balls',len(d))
def r(q,col='went'):
    n=len(q); p=q[col].mean() if n else float('nan'); return '%.1f (%.1f) n %d'%(100*p,100*(p*(1-p)/max(n,1))**.5,n)
print('T1. went to second, by the batter\'s sprint speed (thirds), runner on first in the middle half of sprint speed')
mid=d[d.r1.between(d.r1.quantile(.25),d.r1.quantile(.75))&d.bs.notna()]; c=mid.bs.quantile([1/3,2/3]).values; print(' cuts ft/s %.2f %.2f'%tuple(c))
for (a,b),n in zip(EV,en):
    q=mid[(mid.ev>=a)&(mid.ev<b)]; print(' ',n,'| slow',r(q[q.bs<c[0]]),'| middle',r(q[(q.bs>=c[0])&(q.bs<c[1])]),'| fast',r(q[q.bs>=c[1]]))
    print('      double plays of 100: slow',r(q[q.bs<c[0]],'turn'),'| fast',r(q[q.bs>=c[1]],'turn'))
print('T1b. the same, every runner'); al=d[d.bs.notna()]; c=al.bs.quantile([1/3,2/3]).values
for (a,b),n in zip(EV,en):
    q=al[(al.ev>=a)&(al.ev<b)]; print(' ',n,'| slow',r(q[q.bs<c[0]]),'| fast',r(q[q.bs>=c[1]]),'| out at second of 100 gone: slow',r(q[(q.bs<c[0])&q.went],'out2'),'fast',r(q[(q.bs>=c[1])&q.went],'out2'))
print('T2. full count against the rest, by outs: went; out at second of 100 gone; nobody out')
d['none']=~d.went&~d.out1
for o in (0,1):
    for fl,n in ((True,'3-2'),(False,'other')):
        q=d[(d.outs==o)&(d.full==fl)]; print('  outs',o,n,'| went',r(q),'| won',r(q[q.went],'out2'),'| nobody out',r(q,'none'),'| first only',r(q,'out1'))
print('T3. by outs, counts other than 3-2, by speed')
for (a,b),n in zip(EV,en):
    q=d[(d.ev>=a)&(d.ev<b)&~d.full]; print(' ',n,'| 0 out',r(q[q.outs==0]),'| 1 out',r(q[q.outs==1]))
print('T4. nobody out, and won of 100 gone, by speed')
for (a,b),n in zip(EV,en):
    q=d[(d.ev>=a)&(d.ev<b)]; print(' ',n,'| nobody out',r(q,'none'),'| won',r(q[q.went],'out2'),'| share of balls at 3-2: %.1f'%(100*q.full.mean()))
print('T5. by the runner\'s sprint speed (thirds): went; won'); c=d.r1.quantile([1/3,2/3]).values
for (a,b),n in zip(EV,en):
    q=d[(d.ev>=a)&(d.ev<b)&d.r1.notna()]; print(' ',n,'| slow',r(q[q.r1<c[0]]),r(q[(q.r1<c[0])&q.went],'out2'),'| fast',r(q[q.r1>=c[1]]),r(q[(q.r1>=c[1])&q.went],'out2'))
print('T6. what the plays that went and got no out at second are (events, counts), and all events of the set')
q=d[d.went&~d.out2]; print(' ',q.e.value_counts().to_dict(),'of went',int(d.went.sum())); print(' all:',d.e.value_counts().to_dict())
print(' fielders_choice (nobody out) of 100 gone, by speed:',' '.join('%.1f'%(100*((x.e=='fielders_choice')&x.went).sum()/max(x.went.sum(),1)) for x in [d[(d.ev>=a)&(d.ev<b)] for a,b in EV]),'| by the runner\'s third (slow, middle, fast): ',' '.join('%.1f'%(100*((x.e=='fielders_choice')).sum()/max(x.went.sum(),1)) for x in [d[d.r1<c[0]],d[(d.r1>=c[0])&(d.r1<c[1])],d[d.r1>=c[1]]]))
print(' fielders_choice_out of 100 gone, by man (first, second, third, short):',' '.join('%.1f'%(100*(x.e=='fielders_choice_out').sum()/max(x.went.sum(),1)) for x in [d[d.end==k] for k in (3,4,5,6)]),'| fielders_choice:',' '.join('%.1f'%(100*(x.e=='fielders_choice').sum()/max(x.went.sum(),1)) for x in [d[d.end==k] for k in (3,4,5,6)]))
print('T7. nobody out (a fielder\'s choice) of 100 gone, by feet from second where he had it, and how many of the gone he took to the bag himself (one man named in the play)')
for a,b in ((0,20),(20,40),(40,70),(70,300)):
    x=d[(d.d2>=a)&(d.d2<b)&d.went]; print('  %d to %d ft: n %d, nobody out %.1f (%.1f), one man only %.0f of 100'%(a,b,len(x),100*(x.e=='fielders_choice').mean(),100*((x.e=='fielders_choice').mean()*(1-(x.e=='fielders_choice').mean())/max(len(x),1))**.5,100*(x.men<=1).mean()))
x=d[d.went&(d.men<=1)]; y=d[d.went&(d.men>1)]; print('  one man only: n %d, nobody out %.1f | more men: n %d, nobody out %.1f'%(len(x),100*(x.e=='fielders_choice').mean(),len(y),100*(y.e=='fielders_choice').mean()))
