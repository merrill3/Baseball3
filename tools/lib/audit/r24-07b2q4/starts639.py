# 7b2q4 part 3: how deep MLB's infielders start (Savant's 15 ft squares, the man charged with the ball), by who is on. Needs r24-07b2f/join.py's /root/w/j.pkl. Writes /root/w/s639.pkl.   python3 -I -W ignore starts639.py > out/starts.txt
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import pandas as pd,numpy as np,glob
from lib639 import nobunt
C='game_pk at_bat_number game_date home_team outs_when_up on_1b on_2b on_3b inning bat_score fld_score game_type'.split()
j=pd.read_pickle('/root/w/j.pkl')[['game_pk','at_bat_number','y','pos','stand','sx','sy','hit','err','launch_angle']]
b=pd.concat([pd.read_csv(f,usecols=C,low_memory=False,encoding='utf-8-sig') for f in glob.glob('/root/w/bip/bip-*.csv')]).drop_duplicates(['game_pk','at_bat_number'])
j=j.merge(b,on=['game_pk','at_bat_number']); j=j[(j.game_type=='R')&(j.home_team!='COL')&(j.launch_angle<=9)]; n0=len(j); j=nobunt(j).copy(); print('bunts the words miss, dropped',n0-len(j)); j['n']=j.groupby(['game_pk','at_bat_number']).pos.transform('size'); print('plays with a start',len(j),'| two men for one ball (dropped)',(j.n>1).sum()); j=j[j.n==1]
j['d']=np.hypot(j.sx+7,j.sy-6.5); j['occ']=j.on_1b.notna()*1+j.on_2b.notna()*2+j.on_3b.notna()*4; j['diff']=j.fld_score-j.bat_score; j=j.rename(columns={'outs_when_up':'outs'})
N={3:'first',4:'second',5:'third',6:'short'}; Y=(2024,2025,2026); e=j[j.occ==0]; line={}
print('\nCONTROL, nobody on: depth in ft, 2 10 25 50 75 90 98 of 100; the line is the 2nd')
for p in N:
    for s in 'RL': x=e[(e.pos==p)&(e.stand==s)].d; line[p,s]=np.percentile(x,2); print('  %-6s %s %6d  '%(N[p],s,len(x))+' '.join('%4.0f'%v for v in np.percentile(x,[2,10,25,50,75,90,98])))
print('  the squares themselves put a start off by about 4 ft (15/sqrt 12) in each direction')
j['line']=[line.get((p,s),np.nan) for p,s in zip(j.pos,j.stand)]; j['under']=j.d<j.line-1e-6; e=j[j.occ==0]; mid=j.pos.isin((4,6)); j['at']=np.where(~mid,'',np.where(j.d<118,'in',np.where(j.under,'half','back'))); j.to_pickle('/root/w/s639.pkl')
T=j[(j.occ>=4)&(j.occ<7)&(j.outs<2)]
def hist(x): h=np.histogram(x,np.arange(60,196,7.5))[0]; return ' '.join('%4.1f'%(100*v/max(len(x),1)) for v in h)
print('\nHOW DEEP, of 100 starts, by 7.5 ft from 60: %s'%' '.join('%4.0f'%v for v in np.arange(60,188,7.5)))
for p in N:
    for n,x in (('nobody on',e),('man on 3rd, 0 or 1 out',T),('man on 3rd, two out',j[(j.occ>=4)&(j.occ<7)&(j.outs==2)]),('man on 2nd alone, 0 or 1',j[(j.occ==2)&(j.outs<2)])):
        x=x[x.pos==p]; print('  %-6s %-24s %5d | %s'%(N[p],n,len(x),hist(x.d)))
print('\nUNDER THE LINE, of 100 (plays)'); 
def row(n,f):
    print('  %-30s '%n+' | '.join('%s %s all %5.1f (%d)'%(N[p],' '.join('%5.1f'%(100*x[x.y==y].under.mean()) for y in Y),100*x.under.mean(),len(x)) for p in (3,4,5,6) for x in [f[f.pos==p]]))
row('nobody on',e); row('second alone, 0 or 1 out',j[(j.occ==2)&(j.outs<2)]); row('man on third, two out',j[(j.occ>=4)&(j.occ<7)&(j.outs==2)])
for o,n in ((4,'third'),(5,'first and third'),(6,'second and third')):
    for u in (0,1): row('%s, %d out'%(n,u),T[(T.occ==o)&(T.outs==u)])

# written after the humps were seen: at short and second the starts with a man on third fall in three: under 118 ft (in), 118 to the line (half way), the line and past (back)
M=T[T.pos.isin((4,6))]; print('\nWHERE SHORT AND SECOND STAND, man on third, 0 or 1 out: in (under 118 ft), half way, back; in by year; error on in')
def w(n,x):
    p=(x['at']=='in').mean(); by=[100*(x[x.y==y]['at']=='in').mean() for y in Y]; er=max(100*(p*(1-p)/max(len(x),1))**.5,np.nanstd(by,ddof=1)/3**.5); print('  %-44s %5d | in %5.1f (%.1f) half %5.1f back %5.1f | in %s'%(n,len(x),100*p,er,100*(x['at']=='half').mean(),100*(x['at']=='back').mean(),' '.join('%5.1f'%v for v in by)))
w('all',M); w('short',M[M.pos==6]); w('second',M[M.pos==4]); w('nobody on',e[e.pos.isin((4,6))].assign(at=lambda q:np.where(q.d<118,'in',np.where(q.under,'half','back'))))
SC=[('ahead 3+',lambda x:x['diff']>2),('ahead 1, 2',lambda x:x['diff'].between(1,2)),('level',lambda x:x['diff']==0),('behind 1, 2',lambda x:x['diff'].between(-2,-1)),('behind 3+',lambda x:x['diff']<-2)]; IN=[('1 to 3',lambda x:x.inning<4),('4 to 6',lambda x:x.inning.between(4,6)),('7 on',lambda x:x.inning>6)]
for o,n in ((4,'third'),(5,'first and third'),(6,'second and third')):
    for u in (0,1): w('%s, %d out'%(n,u),M[(M.occ==o)&(M.outs==u)])
for a,f in SC:
    w('defense '+a,M[f(M)])
    for b,g in IN: w('   inning '+b,M[f(M)&g(M)])
for o,n in ((5,'first and third'),(4,'third or second and third')):
    x=M[M.occ==5] if o==5 else M[M.occ!=5]
    for u in (0,1):
        for a,f in SC: q=x[x.outs==u]; w('%s, %d out, %s'%(n,u,a),q[f(q)])
