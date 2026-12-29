# 7b2q4 part 5: a man not forced on an infielder's grounder, MLB beside hbfw, near and its two halves (631 to 634).   python3 -I -W ignore beside639.py > out/beside.txt
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib639 import *; import glob
A=('hbfw','near','nearD','nearR'); M=mlb(); O={a:ours(a) for a in A}; u=lambda d,st,o:d[(d.st==st)&(d.outs==o)]; miss={a:0 for a in A}
print('held / up / out at the next base / inning over, of 100: MLB | '+' | '.join(A)+'   (within: every one of the four within 8 of MLB)')
for st,k in (('2',2),('3',3),('13',3),('23',3),('23',2)):
    for o in (0,1):
        f=lambda d:[pct(u(d,st,o),'r%d'%k,v) for v in ('held','up','out','over')]; m=f(M); L=[f(O[a]) for a in A]
        for a,x in zip(A,L): miss[a]+=max(abs(p-q) for p,q in zip(m,x))<=8
        print('  on %-3s %d out, man on %d | %s | %s'%(st,o,k,' '.join('%5.1f'%v for v in m),' | '.join(' '.join('%5.1f'%v for v in x) for x in L)))
print('cells within 8, of 10:',miss)
print('\nOUT, of 100 who go, by who had it (plays that go)'); P=[('pitcher, catcher',(1,2)),('first',(3,)),('second',(4,)),('third',(5,)),('short',(6,))]
for n,k,g in (('man on third',3,lambda d:d.st!='2'),('man on second alone',2,lambda d:d.st=='2')):
    for q,ps in P:
        f=lambda d:(lambda x:'%5.1f (%4d)'%(pct(x,'r%d'%k,'out'),len(x)))(d[g(d)&(d.outs<2)&d.pos.isin(ps)&d['r%d'%k].isin(['up','out'])]); print('  %-20s %-17s %s | %s'%(n,q,f(M),' | '.join(f(O[a]) for a in A)))
print('\nA LEAGUE-SEASON'); C=[('out on the man on third',lambda x:(x.outs<2)&(x.r3=='out')),('out on the man on second',lambda x:(x.outs<2)&(x.r2=='out')),('an error',lambda x:x.err),('all safe, no error, under two out',lambda x:(x.outs<2)&(x.d=='none')),('the batter only, under two out',lambda x:(x.outs<2)&(x.d=='first')),('batter to second, no double',lambda x:(x.eB>=2)&(x.events!='double') if 'events' in x else x.eB>=2),('plays under two out',lambda x:x.outs<2)]
for n,f in C: print('  %-36s %5.0f | %s'%(n,f(M).sum()/3*30/29,' | '.join('%5.0f'%(f(O[a]).sum()/4*30/28) for a in A)))
print('\nHITS, of 100 fair low balls (no bunt), man on third, not forced, under two out; by season')
c=['game_pk','at_bat_number','events','launch_angle','on_1b','on_2b','on_3b','outs_when_up','home_team']; H=['single','double','triple']; g=lambda d:d[d.on_3b.notna()&~(d.on_1b.notna()&d.on_2b.notna())&(d.outs_when_up<2)&d.events.notna()]
b=pd.concat([pd.read_csv(f,usecols=c+['des','game_date'],low_memory=False,encoding='utf-8-sig') for f in glob.glob('/root/w/bip/bip-*.csv')]).drop_duplicates(['game_pk','at_bat_number']); b=g(b[(b.launch_angle<=9)&(b.home_team!='COL')&~b.des.fillna('').str.contains(r'\bbunt',case=False)]); print('  MLB  %.1f (%d) by year %s'%(100*b.events.isin(H).mean(),len(b),' '.join('%.1f'%(100*x.events.isin(H).mean()) for _,x in b.groupby(b.game_date.str[:4]))))
for a in A:
    v=[]
    for s in (631,632,633,634): d=pd.concat([pd.read_csv(f,sep='\t',usecols=c+['bunt'],low_memory=False) for f in glob.glob('/root/w/r640/%s-%d/*.gz'%(a,s))]); d=g(d[(d.launch_angle<9.5)&(d.bunt!=1)&~d.home_team.isin(('MTL','NM'))]); v.append(100*d.events.isin(H).mean())
    print('  %-5s %.1f (%.1f) by season %s'%(a,np.mean(v),np.std(v,ddof=1)/2,' '.join('%.1f'%x for x in v)))
