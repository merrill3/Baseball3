# 7b2y parts 2 and 3: the count itself, fumbles and thrown errors on ground balls, MLB by year and ours beside.   python3 -I -W ignore part2a.py > out/part2a.txt   (after join645.py)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib645 import *
b=mlb(); O=ours(); o=O[(O.game==0)&(O.foul==0)]; NG=G(b); f=2430/NG; fo=2430/(O.game==1).sum(); print('games',NG,(O.game==1).sum())
Y=sorted(b.y.unique()); gy=b.groupby('y').game_pk.nunique()
print('\nA. Errors that lost the first out of a play, a league-season: MLB (2024 2025 2026), ours'); 
def cnt(lab,m,mo): print('  %-58s %5.0f (%s)   ours %5.0f'%(lab,m.sum()*f,' '.join('%.0f'%(m[b.y==y].sum()*2430/gy[y]) for y in Y),mo.sum()*fo))
F=b.k.eq('first'); fo1=o.k.eq('first'); fc=b.bs.str.startswith('FC')
cnt('all',F,fo1); cnt('... the batter charged as on by the error',F&~fc,fo1&False); cnt('... written a fielder\'s choice with an error',F&fc,fo1&False); cnt('... of these with a man on first',F&fc&b.on_1b.notna(),fo1&False)
for k,n in (('F','fielded'),('T','thrown'),('C','the catch of a throw missed')):
    for a in (False,True): cnt('%s, %s'%('in the air' if a else 'on the ground',n),F&b.E.eq(k)&(b.air==a),fo1&o.E.eq(k)&(o.air==a))
cnt('error on a hit',b.k.eq('hit'),o.k.eq('hit')); cnt('error on an out',b.k.eq('out'),o.k.eq('out'))
o['occ']=o.occ.astype(int); g=b[~b.air&b.pos.between(1,6)].copy(); og=o[o.k0.eq('g')].copy(); PS=[1,2,3,4,5,6]
print('\nB. By who, on the ground, a league-season; MLB, ours'); 
t=lambda d,m,ff:(d[m].groupby('by').size()*ff).reindex(PS).fillna(0).round(0).astype(int).tolist()
for k in 'FTC': print('  ',k,'MLB',t(g,g.k.eq('first')&g.E.eq(k),f),' ours',t(og,og.k.eq('first')&og.E.eq(k),fo),' (P C 1B 2B 3B SS)')
print('   grounders handled',(g.groupby('pos').size()*f).round(0).astype(int).tolist(),' ours',(og.groupby('pos').size()*fo).round(0).astype(int).tolist())
g['F']=g.k.eq('first')&g.E.eq('F'); og['F']=og.k.eq('first')&og.E.eq('F'); g['T']=g.E.eq('T')&(g.by==g.pos)&(g.k.isin(['first','hit'])); og['T']=og.k.eq('first')&og.E.eq('T')
g['T1']=g.k.eq('first')&g.E.eq('T')&(g.by==g.pos)
print('\nC. Fumbles, of 1,000 grounders he handled')
for p in PS: print(PN[p]); show('MLB',g[g.pos==p].F,g[g.pos==p].y); show('ours',og[og.pos==p].F,og[og.pos==p].y)
print('\n   by whether a force stood (a man on first): MLB, ours')
for lab,m,mo in (('nobody on first',g.on_1b.isna(),(og.occ&1)==0),('man on first',g.on_1b.notna(),(og.occ&1)==1)): show('MLB '+lab,g[m].F,g[m].y); show('ours '+lab,og[mo].F,og[mo].y)
print('\nD. Wild throws, of 1,000 grounders he handled and did not fumble: those that lost the first out, and those on an infield hit')
for p in PS:
    x,z=g[(g.pos==p)&~g.F],og[(og.pos==p)&~og.F]; print(PN[p]); show('MLB, lost the out',x.T1,x.y); show('MLB, on a hit',x.k.eq('hit')&x['T'],x.y); show('ours',z['T'],z.y)
print('\nE. Wild throws by the base thrown to, of 1,000 throws there (made for an out or lost: the first throw of the play)')
def first(ev):   # the first throw of the play that got an out: thrower, taker, base
    s=re.sub(r'[!?#]','',ev).split('/')[0].split('.')[0]; m=re.match(r'(\d)(\d)(?:\(([123B])\))?',s)
    if not m: return None
    return int(m[1]),int(m[2]),1 if m[3] in(None,'B') else int(m[3])+1
A=g.ev.map(first); g['tt']=[a[0] if a else np.nan for a in A]; g['tk']=[a[1] if a else np.nan for a in A]; g['tb']=[a[2] if a else np.nan for a in A]
w=g.k.eq('first')&g.E.isin(['T','C']); g.loc[w,'tb']=g.b1[w]; g.loc[w,'tt']=np.where(g.E[w]=='C',g.thr[w],g.by[w]); g.loc[w,'tk']=np.where(g.E[w]=='C',g.by[w],np.nan)
og['thrown']=og.b.notna()&(og.car==0)
for p in PS:
    for ba in (1,2,3,4):
        x=g[(g.tt==p)&(g.pos==p)&(g.tb==ba)]; z=og[(og.pos==p)&og.thrown&(og.b==ba)]
        if len(x)>=300: show('MLB %s to %d'%(PN[p],ba),x.k.eq('first')&x.E.eq('T'),x.y); show('   its catch missed',x.k.eq('first')&x.E.eq('C'),x.y); (len(z) and show('  ours',z['T'],z.y))
g.to_pickle('/root/w/g.pkl')
print('\nF. The catch of a throw missed, by who took it, of 1,000 (outs by a throw and misses)'); T=g[g.tk.notna()&g.tb.notna()]
for ba in (1,2,3,4):
    for p in PS:
        x=T[(T.tk==p)&(T.tb==ba)]
        if len(x)>=300: show('%s at %d'%(PN[p],ba),x.k.eq('first')&x.E.eq('C'),x.y)
