# 7b2h9 part 1: MLB's outfield hits rise a little with the batter's speed too: where, and are they balls off a glove; and errors with hits.   python3 -I -W ignore of9.py   -> out/of.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib9 import *
s=pd.read_pickle('/root/w/r9-MLB.pkl').merge(Q[['ab','off']].drop_duplicates('ab').rename(columns={'off':'of_'}),on='ab',how='left'); s['og']=(s.of_==True)*1; s['tru']=((s.ofh==1)&(s.og==0))*1; s['on']=((s.hit==1)|(s.err==1))*1; resid(s,('og','tru','on'))
for c,n in (('og','off a glove to an outfielder'),('tru','through untouched'),('on','hits and errors')): print('%-30s %.2f of 100, slope %s, by year'%(n,100*s[c].mean(),sl(s,c)),*[sl(s[s.y==y],c) for y in YS])
D=((-46,-27),(-27,-15),(-15,-5),(-5,5),(5,15),(15,27),(27,46))
print('through untouched, by direction, minus toward third:',*['%d to %d %s'%(*e,sl(s[(s.q>=e[0])&(s.q<e[1])],'tru')) for e in D])
for b,n in ((True,'right'),(False,'left')): print('  %s-handed batters'%n,*['%d to %d %s'%(*e,sl(s[(s.R==b)&(s.q>=e[0])&(s.q<e[1])],'tru')) for e in D])
