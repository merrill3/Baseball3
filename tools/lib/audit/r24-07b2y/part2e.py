# 7b2y part 2: throws to second by their length, and the hurried throw again with the batter's side held (written after part2b's result was seen).   python3 -I -W ignore part2e.py > out/part2e.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib645 import *
import statsmodels.api as sm
g=pd.read_pickle('/root/w/g.pkl'); og=pd.read_pickle('/root/w/g645.pkl'); og['T']=og.k.eq('first')&og.E.eq('T')
g['d2']=np.hypot(g.x,g.yy-127.28); og['d2']=np.hypot(og.ix,og.iy-127.28); x=g[(g.tb==2)&(g.tt==g.pos)]; z=og[(og.b==2)&(og.car==0)]
print('N. The first throw to second lost, by its length (where Savant marks the ball; ft), of 1,000')
for a,b in ((0,30),(30,50),(50,70),(70,90),(90,150)):
    for p in ((4,6),(5,),(1,),(3,)):
        q=x[(x.d2>=a)&(x.d2<b)&x.pos.isin(p)]; r=z[(z.d2>=a)&(z.d2<b)&z.pos.isin(p)]
        if len(q)>=200: show('%d to %d, MLB %s'%(a,b,'/'.join(PN[i] for i in p)),q.E.eq('T')&q.k.eq('first'),q.y); (len(r)>200 and show('    ours',r['T'],r.y))
j=pd.read_pickle('/root/w/j645.pkl'); j=j[(~j.air)&j.pos.between(4,6)&j.slack.notna()].merge(g[['game_pk','at_bat_number','F','tb']],on=['game_pk','at_bat_number'],suffixes=('','_g')); j['T']=j.E.eq('T')&(j.by==j.pos)&j.k.isin(['first','hit'])
hit=j.hit.astype(bool); t1=~j.F&((j.b1.eq(1)&j['T'])|(hit&j['T'])|(j.tb.eq(1)&~j['T'])|(hit&~j['T']))
def run(lab,d,y):
    f=lambda q:pd.DataFrame({'batter .1 s quicker':(4.45-q.hp_to_1b)*10,'the ball .1 s longer on its way':(q.tm-1.5)*10,'left-handed batter':(q.stand=='L')*1.,'log of length':np.log(q.d1/115),'feet, 10':q.ft/10,'going away (45 deg)':np.where(q.ft>=5,q.ang,90)/45-2,'third':(q.pos==5)*1.,'short':(q.pos==6)*1.})
    R=[sm.GLM(q[y].astype(float),sm.add_constant(f(q).astype(float)),family=sm.families.Binomial()).fit() for q in [d[d.y==v] for v in (2024,2025,2026)]+[d]]; print('\n'+lab)
    for c in R[-1].params.index: print('  %-32s %+.2f (%.2f)  years %s'%(c,R[-1].params[c],max(R[-1].bse[c],np.std([r.params[c] for r in R[:-1]],ddof=1)/3**.5),' '.join('%+.2f'%r.params[c] for r in R[:-1])))
run('O. wild throws to first, outs and errors',j[t1&~hit],'T'); run('   with infield hits',j[t1],'T'); run('   fumbles',j,'F')
o=og[og.b.eq(1)&(og.car==0)&(og.pos>=4)]; print('\nlength to first, ft: MLB (outs and errors) by position',j[t1&~hit].groupby('pos').d1.mean().round(0).to_dict(),' ours',o.groupby('pos').d1.mean().round(0).to_dict())
