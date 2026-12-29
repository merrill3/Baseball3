# 7b2q4: 1. outs on a man not forced, by year; 2. how many bunts the words miss stand in 623's and 628's rows (first out on a low ball, every state), and what those gates' numbers are without them.   python3 -I -W ignore forced639.py > out/forced.txt
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib639 import *; import glob
M=mlb(); M=M[M.outs<2]; print('OUT ON HIM, counted, by year: third',M[M.r3.isin(['out','oth'])].groupby('y').size().to_dict(),'second',M[M.r2.isin(['out','oth'])].groupby('y').size().to_dict(),'all plays',M.groupby('y').size().to_dict(),'| team-games a year, half',GM)
C='game_pk at_bat_number game_date game_type home_team events des bb_type launch_angle hit_location outs_when_up on_1b on_2b on_3b inning'.split()
q=pd.concat([pd.read_csv(f,usecols=C,low_memory=False,encoding='utf-8-sig') for f in glob.glob('/root/w/bip/bip-*.csv')]).drop_duplicates(['game_pk','at_bat_number']); w=q.des.fillna('').str.lower()
q=q[(q.game_type=='R')&(q.launch_angle<=9)&(q.hit_location<7)&(q.outs_when_up<2)&(q.home_team!='COL')&~w.str.contains('bunt')]; q['occ']=q.on_1b.notna()*1+q.on_2b.notna()*2+q.on_3b.notna()*4
k=q.index if q.index.is_unique else None; q=q.reset_index(drop=True); g=nobunt(q); q['bu']=~q.index.isin(g.index)
print('\nLOW BALLS TO AN INFIELDER, under two out: plays, choices with an out named, bunts among them that the words miss')
c=q.events.isin(['fielders_choice_out','fielders_choice']); w=q.des.str.lower()
for o,n in ((1,'1'),(2,'2'),(3,'12'),(4,'3'),(5,'13'),(6,'23'),(7,'123')): x=q[q.occ==o]; print('  on %-4s %6d %5d %4d'%(n,len(x),c[x.index].sum(),x.bu.sum()),x[x.bu].events.value_counts().to_dict(),x[x.bu].groupby(x[x.bu].game_date.str[:4]).size().to_dict())
q=q[~q.events.isin(['field_error','catcher_interf'])]; print('\nAN OUT AT HOME on first and third, of 100 plays, errors out (all-safe choices in): with the bunts, without')
x=M[(M.st=='13')&(M.d!='error')]; R=pd.read_pickle('/root/w/m639.pkl'); keep=nobunt; import lib639; lib639.nobunt=lambda z:z; W=lib639.mlb(); W=W[(W.st=='13')&(W.outs<2)&(W.d!='error')]
f=lambda z:100*z.r3.isin(['out','oth']).mean(); print('  %.1f (%d) | %.1f (%d)'%(f(W),len(W),f(x),len(x)))
