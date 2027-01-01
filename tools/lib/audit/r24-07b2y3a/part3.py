# 7b2y3a parts 3 and 4: errors on hits, the turn.   python3 -I -W ignore part3.py > out/part3.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib729 import *
M,O=load(); M=M[~M.bunt].copy(); J,Z=O['joined'],O['off']; HB={'single':1,'double':2,'triple':3}
M['hb']=M.events.map(HB); H=M[M.hit&M.hb.notna()&M.pos.notna()].copy(); Os={}
for a,o in O.items(): x=o[o.hit&o.code.ne('HR')&(o.foul==0)].copy(); x['hb']=x.code.map({'1B':1,'2B':2,'3B':3}); x['E']=np.where(x.what.eq('hit'),'F',None); Os[a]=x
def who(d,m,full): f=2430/full.game_pk.nunique(); return (d[m].groupby('by').size()*f).reindex(range(1,10)).fillna(0).round(0).astype(int).tolist()
print('\nA. On a hit, a league-season (P C 1B 2B 3B SS LF CF RF)')
for k in 'FTC': print('MLB',{'F':'misplay','T':'throw','C':'missed catch'}[k],who(H,H.what.eq('hit')&H.E.eq(k),M))
for a in O: print(a,who(Os[a],Os[a].what.eq('hit'),O[a]))
for n,m in (('infielder had it first',lambda d:d.pos.le(6)),('outfielder had it first, his error',lambda d:d.pos.ge(7)&d.by.ge(7)),('outfielder had it first, an infielder\'s error',lambda d:d.pos.ge(7)&d.by.le(6))): print('  %-46s MLB %5.0f %s joined %.0f off %.0f'%(n,*cnt(M,(H.what.eq('hit')&m(H)).reindex(M.index,fill_value=False)),*[cnt(O[a],(Os[a].what.eq('hit')&m(Os[a])).reindex(O[a].index,fill_value=False))[0] for a in O]))
print('\nB. Of 1,000 hits (error) [years]')
for n,m in (('outfield, nobody on',lambda d:d.pos.ge(7)&d.occ.eq(0)),('outfield, somebody on',lambda d:d.pos.ge(7)&d.occ.gt(0))):
    q=H[m(H)]; print(n); print('  MLB misplay',rate(q,q.what.eq('hit')&q.E.eq('F')&q.by.ge(7))); print('  MLB throw  ',rate(q,q.what.eq('hit')&q.E.eq('T')&q.by.ge(7)))
    for a in O: q=Os[a][m(Os[a])]; print('  '+a,rate(q,q.what.eq('hit')))
for h in (1,2,3): q=H[H.pos.ge(7)&H.hb.eq(h)]; x=Os['joined']; x=x[x.pos.ge(7)&x.hb.eq(h)]; print('  outfield, a hit of',h,'MLB',rate(q,q.what.eq('hit')&q.by.ge(7)),'joined',rate(x,x.what.eq('hit')))
for h in (0,1,2): q=H[H.pos.ge(7)&H.occ.gt(0)&H.o.eq(h)]; print('  outfield throws, somebody on, outs',h,rate(q,q.what.eq('hit')&q.E.eq('T')&q.by.ge(7)))
g=H[H.pos.le(6)&H.ball.eq('ground')]; print('infield hits on the ground: MLB',rate(g,g.what.eq('hit')),' his own throw',rate(g,g.what.eq('hit')&g.E.eq('T')&g.by.eq(g.pos)),'; such hits a season: MLB %.0f'%(len(g)*2430/M.game_pk.nunique()),{a:round(((x.pos<=6)&x.ball.eq('ground')).sum()*2430/O[a].game_pk.nunique()) for a,x in Os.items()})
for n,m in (('nobody on',g.occ.eq(0)),('somebody on',g.occ.gt(0))): print('   ',n,rate(g[m],g[m].what.eq('hit')&g[m].E.eq('T')&g[m].by.eq(g[m].pos)))
for p in (1,3,4,5,6): q=g[g.pos.eq(p)]; print('    by',PN[p],rate(q,q.what.eq('hit')&q.E.eq('T')&q.by.eq(p)))
print('\nC. Bases and runs beyond the same hit without an error (same hit, field, bases, outs)')
def adv(d):   # bases moved, batter and runners
    t=d.bt.astype(float).copy()
    for i in (1,2,3): t+=np.where(d.occ.astype(int)&(1<<(i-1)),d['r%d'%i].astype(float).fillna(i)-i,0)
    return t
def over(d,sel,n):
    d=d[d.w.notna()].copy(); d['ad']=adv(d); d['pp']=d.pos.ge(7); key=['hb','pp','occ','o']; d['occ']=d.occ.astype(int); b0=d[~d.what.eq('hit')].groupby(key)[['ad','w']].mean(); z=d[d.what.eq('hit')&sel.reindex(d.index)]; v=z[['ad','w']].values.astype(float)-b0.reindex(pd.MultiIndex.from_frame(z[key])).values
    c=len(z)*n; a,w=np.nanmean(v,axis=0); print('   %.0f a season x %.2f bases, %.2f runs (%.2f) = %.0f bases, %.0f runs; batter moved a base or more past the hit %.0f of 100'%(c,a,w,np.nanstd(v[:,1])/np.sqrt(len(v)),c*a,c*w,100*(z.bt>z.hb).mean()))
fM=2430/M.game_pk.nunique()
for n,s in (('MLB outfielder misplay',H.by.ge(7)&H.E.eq('F')),('MLB outfielder throw',H.by.ge(7)&H.E.eq('T')),('MLB infielder, all',H.by.le(6)),('  his throw on a ground-ball hit',H.by.le(6)&H.E.eq('T')&H.ball.eq('ground')),('  the rest',H.by.le(6)&~(H.E.eq('T')&H.ball.eq('ground')))): print(n); over(H,s,fM)
for a in O: print(a); over(Os[a],Os[a].hit,2430/O[a].game_pk.nunique())
print('\nD. The turn')
e=M.ev.str.replace(r'[!?#]','',regex=True); low=M.ball.eq('ground')&M.o.lt(2); q=M.what.eq('onout')
fc=e.str.match(r'\d+\(1\)'); step=e.str.match(r'\d\(1\)'); back=e.str.match(r'\d*3\(B\)|3/|\d3/'); oth=e.str.match(r'\d+\([23]\)')
for n,m in (('after a force at second',fc),('  he stepped on it himself',step),('  after a feed',fc&~step),('after a force at third or home',oth),('ground, batter out first (a throw behind or ahead)',back&M.ball.eq('ground'))): a=cnt(M,q&m); d=M[low&m]; print('  %-50s MLB %4.0f %s; of 1,000 such outs %s'%(n,*a,rate(d,d.what.eq('onout'))))
print('   kinds',{k:round(((q&fc)&M.E.eq(k)).sum()*fM) for k in 'FTC'},' all on an out',cnt(M,q),' in the air',cnt(M,q&M.ball.isin(['line','fly','pop'])))
tw=fc&(e.str.match(r'\d+\(1\)\d+')|(q&M.E.isin(['T','C']))); d=M[low&tw]; print('   of 1,000 doubles turned or lost to it: MLB',rate(d,d.what.eq('onout')))
for a,o in O.items():
    r=o[o.rl.notna()&(o.foul==0)]; print('  ours',a,'relay errors',cnt(o,o.what.eq('onout')),'of 1,000 relays',rate(r,r.what.eq('onout')),{('self' if c else 'fed')+' at %d'%b:len(x)*2430//o.game_pk.nunique() for (b,c),x in r[r.what.eq('onout')].groupby(['b','car'])}); dt=r[(r.made>=2)|r.what.eq('onout')]; print('   of 1,000 doubles turned or lost to it',rate(dt,dt.what.eq('onout')))
