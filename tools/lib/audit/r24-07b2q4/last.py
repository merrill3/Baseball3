# 7b2q4: the few pooled counts the report quotes.   python3 -I -W ignore last.py > out/last.txt
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib639 import *
M,O=mlb(),ours(); f=lambda k:(lambda x:pct(x,'r%d'%k,'up')+pct(x,'r%d'%k,'out'))
for n,d in (('MLB',M),('ours',O)):
    for t,k,g in (('man on third, all',3,d.st!='2'),('  short or second had it',3,(d.st!='2')&d.pos.isin((4,6))),('  pitcher or corner',3,(d.st!='2')&d.pos.isin((1,3,5))),('man on second alone',2,d.st=='2'),('  behind him',2,(d.st=='2')&(d.side=='behind')),('  in front',2,(d.st=='2')&(d.side=='front')),('man on second behind third',2,d.st=='23')):
        x=d[g&(d.outs<2)]; x=x[x['r%d'%k]!='over']; print('%-5s %-30s %5d goes %5.1f (%.1f) by season %s | up %5.1f out %4.1f'%(n,t,len(x),f(k)(x),err(x,f(k)),' '.join('%.1f'%f(k)(x[x.y==y]) for y in sorted(x.y.unique())),pct(x,'r%d'%k,'up'),pct(x,'r%d'%k,'out')))
b=M[(M.outs<3)&(M.eB>=2)&(M.events!='double')]; print('batter to second a season: by event',(b.events.value_counts()/3*30/29).round(0).to_dict())
b=O[O.eB>=2]; print('ours',(b.code.value_counts()/4*30/28).round(0).to_dict())
x=M[(M.outs<2)]; o=O[O.outs<2]; print('MLB the batter only %.1f of 100, ours %.1f'%(pct(x,'d','first'),pct(o,'d','first')))
