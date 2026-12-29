# 7b2y parts 2 and 3: drops, errors on hits, on an out, the turn of a double play; where everyone ends and what it costs. MLB by year, ours beside.   python3 -I -W ignore part2c.py > out/part2c.txt   (after part2a.py)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib645 import *
b=mlb(); O=ours(); o=O[(O.game==0)&(O.foul==0)].copy(); o['occ']=o.occ.astype(int); NG=G(b); f=2430/NG; fo=2430/(O.game==1).sum(); RE=pd.read_pickle('/root/w/re645.pkl'); j=pd.read_pickle('/root/w/j645.pkl')
print('foul flies dropped, ours, a league-season %.0f (MLB 30, 637)'%(O.fe.sum()*fo))
# --- drops
c=b[b.air&b.pos.notna()&~b.hit&(b.tr|b.E.eq('F'))].copy(); c['D']=c.k.eq('first')&c.E.eq('F')&(c.by==c.pos)
P=np.array([x if isinstance(x,list) else [np.nan]*2 for x in o.p],float); S=np.array([x if isinstance(x,list) else [np.nan]*2 for x in o.st],float); o['ft']=np.hypot(*(P-S).T)
oc=o[o.k0.eq('a')].copy(); oc['D']=oc.code.eq('E')
print('\nG. Drops: fair balls in the air he had or should have had, of 1,000 caught or dropped')
for p in (1,3,4,5,6,7,8,9): show('MLB '+PN[p],c[c.pos==p].D,c[c.pos==p].y); show('  ours',oc[oc.pos==p].D,oc[oc.pos==p].y)
for lab,q in (('infielders',[1,3,4,5,6]),('outfielders',[7,8,9])):
    show('MLB '+lab,c[c.pos.isin(q)].D,c[c.pos.isin(q)].y); show('  ours',oc[oc.pos.isin(q)].D,oc[oc.pos.isin(q)].y)
    for bb in ('line_drive','fly_ball','popup'): m=c.pos.isin(q)&c.bb_type.eq(bb); show('MLB    '+bb,c[m].D,c[m].y); z=oc[oc.pos.isin(q)&oc.bb.eq({'line_drive':'line','fly_ball':'fly','popup':'popup'}[bb])]; show('    ours',z.D,z.y)
ja=j[j.air&~j.hit.astype(bool)&(j.pos>=7)].copy(); ja['D']=ja.k.eq('first')&ja.E.eq('F'); a=c[c.pos>=7].D.agg(['sum','size']); r=(a['sum']/ja.D.sum())/((a['size']-a['sum'])/(~ja.D).sum()); print('  (joined plays: a drop weighs %.2f of a catch)'%r)
def jr(q): 
    k,n=q.D.sum()*r,(~q.D).sum()+q.D.sum()*r; e=1000*np.sqrt(max(q.D.sum(),1))*r/n; yy=[1000*z.D.sum()*r/max(1,(~z.D).sum()+z.D.sum()*r) for _,z in q.groupby('y')]; return '%.1f (%.1f) [%s] drops %d'%(1000*k/n,max(e,np.std(yy,ddof=1)/np.sqrt(len(yy))),' '.join('%.1f'%v for v in yy),q.D.sum())
print('  outfielders by how far they ran, ft'); 
for u,v in ((0,20),(20,40),(40,60),(60,80),(80,150)): z=oc[(oc.pos>=7)&(oc.ft>=u)&(oc.ft<v)]; print('   %d to %d: MLB %s; ours %.1f of %d'%(u,v,jr(ja[(ja.ft>=u)&(ja.ft<v)]),1000*z.D.mean(),len(z)))
print("  outfielders by Savant's chance of the catch")
for u,v in ((0,.5),(.5,.8),(.8,.95),(.95,.99),(.99,1.01)): print('   %g to %g: MLB %s'%(u,v,jr(ja[(ja.esr>=u)&(ja.esr<v)])))
print('  ours: hard chances (less than .35 s to spare) dropped %d of %d; easy ones %d of %d'%(oc[oc.hard==1].D.sum(),(oc.hard==1).sum(),oc[oc.hard==0].D.sum(),(oc.hard==0).sum()))
# --- on hits
print('\nH. Errors on hits, a league-season'); h=b[b.k.eq('hit')]; print(pd.crosstab(h.by.map(PN),h.E).reindex(list(PN.values())).fillna(0).mul(f).round(0).astype(int).T.to_string()); print('  ours',(o[o.k.eq('hit')].groupby('P').size()*fo).round(0).to_dict())
print('  MLB infielders\' by the hit:',(h[h.by<=6].groupby(['E','air']).size()*f).round(0).to_dict(),' air True is a hit in the air; fielded by an outfielder first, then an infielder\'s error (relay or cut):',round(((h.by<=6)&(h.pos>=7)).sum()*f))
hh=b[b.hit&~b.hr&b.pos.notna()&b.events.isin(['single','double','triple'])]; oh=o[o.k0.eq('h')&(o.pos>=7)&o.hit].copy(); oh['X']=oh.k.eq('hit')
for lab,m in (('nobody on',lambda d:d.occ==0),('somebody on',lambda d:d.occ>0)):
    for p in (7,8,9):
        q=hh[(hh.pos==p)&m(hh)]; z=oh[(oh.pos==p)&m(oh)]; print(' %s, %s, of 1,000 hits he fielded'%(PN[p],lab)); show('MLB misplayed',q.k.eq('hit')&q.E.eq('F')&(q.by==p),q.y); show('MLB thrown',q.k.eq('hit')&q.E.eq('T')&(q.by==p),q.y); show('ours, one kind',z.X,z.y)
q=hh[(hh.pos<=6)&~hh.air]; show('infield hits on the ground: an error',q.k.eq('hit'),q.y); show('  of these a throw by who had it',q.k.eq('hit')&q.E.eq('T')&(q.by==q.pos),q.y)
print('  where the batter ends on an outfielder\'s error on a single (of 100 at 1 2 3 4): MLB misplayed, thrown; ours'); 
for lab,m in (('misplayed',h.E.eq('F')),('thrown',h.E.eq('T'))):
    q=h[m&(h.by>=7)&h.events.eq('single')]; print('   ',lab,[round(100*(q.bt==i).mean()) for i in (1,2,3,4)],'nobody on',[round(100*(q[q.occ==0].bt==i).mean()) for i in (1,2,3,4)],len(q))
z=o[o.k.eq('hit')&o.code.eq('1B')]; print('    ours',[round(100*(z.bt==i).mean()) for i in (1,2,3,4)])
# --- the turn and other outs
print('\nI. Errors on an out, a league-season'); q=b[b.k.eq('out')]; e2=q.ev.str.replace(r'[!?#]','',regex=True); turn=e2.str.match(r'\d+\(1\)')|e2.str.match(r'\d+\([23]\)'); 
print('  after a force (the turn): %.0f of which thrown %.0f; in the air: %.0f; the rest on the ground %.0f; ours, all on the turn %.0f'%(turn.sum()*f,(turn&q.E.eq('T')).sum()*f,(q.air&~turn).sum()*f,(~q.air&~turn).sum()*f,o.k.eq('out').sum()*fo))
e1=b.ev.str.replace(r'[!?#]','',regex=True); fr=~b.air&(b.o<2)&e1.str.match(r'\d+\(1\)'); two=e1.str.match(r'\d+\(1\)\d+'); w=fr&b.k.eq('out')&b.E.isin(['T','C']); 
show('relay lost, of 1,000 (doubles turned and relays lost)',w[fr&(two|w)],b.y[fr&(two|w)]); show('   of 1,000 forces at second, all',w[fr],b.y[fr]); z=o[o.rl.notna()&(o.b==2)]; show('ours, of all relays',z.k.eq('out'),z.y)
# --- ends
print('\nJ. Where the batter ends when an error lost the first out (of 100: first, second, third, home), and the man on first, second and third (bases he moved: 0 out, 1, 2, 3 up to home)')
x=b[b.k.eq('first')]; z=o[o.k.eq('first')].copy()
def ends(lab,d,yy=True):
    s='%-40s batter %s'%(lab,[round(100*(d.bt==i).mean()) for i in (1,2,3,4)]); s+=' second or better %.0f (%.0f)'%(100*(d.bt>1).mean(),100*np.sqrt((d.bt>1).mean()*(d.bt<=1).mean()/max(1,len(d))))
    if yy: s+=' years '+' '.join('%.0f'%(100*(v.bt>1).mean()) for _,v in d.groupby('y'))
    for i,c0 in ((1,'r1'),(2,'r2'),(3,'r3')):
        q=d[(d.occ.astype(int)&(1<<(i-1)))>0]; r=q[c0].astype(float).fillna(i); 
        if len(q)>=20: s+='; %d: %s [%d]'%(i,[round(100*(r==0).mean())]+[round(100*(r==i+k).mean()) for k in range(0,5-i)],len(q))
    print('  '+s)
print('  the runner lists are of 100: out, stays, one base, two, ...')
for lab,m in (('fumble on the ground',x.E.eq('F')&~x.air),('  first base tried for or batter alone',x.E.eq('F')&~x.air&x.b1.eq(1)),('  a force lost',x.E.eq('F')&~x.air&x.b1.gt(1)),('dropped, infielder',x.E.eq('F')&x.air&(x.by<=6)),('dropped, outfielder',x.E.eq('F')&x.air&(x.by>=7)),('thrown to first',x.E.eq('T')&x.b1.eq(1)),('  by third',x.E.eq('T')&x.b1.eq(1)&(x.by==5)),('  by short',x.E.eq('T')&x.b1.eq(1)&(x.by==6)),('  by second',x.E.eq('T')&x.b1.eq(1)&(x.by==4)),('  by the pitcher',x.E.eq('T')&x.b1.eq(1)&(x.by==1)),('  by first',x.E.eq('T')&x.b1.eq(1)&(x.by==3)),('thrown to second',x.E.eq('T')&x.b1.eq(2)),('thrown to third or home',x.E.eq('T')&x.b1.gt(2)),('catch missed at first',x.E.eq('C')&x.b1.eq(1)),('catch missed at second',x.E.eq('C')&x.b1.eq(2))): ends(lab,x[m])
for lab,m in (('OURS fumble',z.E.eq('F')&~z.air),('OURS thrown to first',z.E.eq('T')&z.b1.eq(1)),('OURS thrown to second',z.E.eq('T')&z.b1.eq(2)),('OURS dropped, infielder',z.E.eq('F')&z.air&(z.pos<=6)),('OURS dropped, outfielder',z.E.eq('F')&z.air&(z.pos>=7))): ends(lab,z[m])
# --- cost
r=o[['r1','r2','r3']].astype(float).values; bt=o.bt.astype(float).values; o['runs']=(r==4).sum(1)+(bt==4); o['outs2']=o.o.astype(int)+o.made; o['occ2']=sum(((r==i).any(1)|(bt==i))*(1<<(i-1)) for i in (1,2,3)); ov=o.outs2>=3
o['w']=np.where(ov,0,o.runs)+RE[np.where(ov,0,o.occ2).astype(int),o.outs2.clip(0,3).astype(int)]-RE[o.occ.values,o.o.astype(int).values]
def cost(d,m,pool): b0=d[pool].groupby(['occ','o']).w.mean(); q=d[m]; v=q.w-b0.reindex(pd.MultiIndex.from_arrays([q.occ,q.o])).values; return v.mean(),v.std()/np.sqrt(len(v)),len(v)
print('\nK. What each costs, runs a play against the same kind of ball turned into an out with the same bases and outs; the same run table for both (a play; one error); runs a league-season')
og=lambda d:~d.air&(d.pos<=6)&d.k.isna()&~d.hit&(d.made>0); oa=lambda d:d.air&d.k.isna()&~d.hit&(d.made>0); H=lambda d:d.hit&d.k.isna()&d.bs.isin(['x']) if False else None
for lab,mm in (('fumble',lambda d:d.k.eq('first')&d.E.eq('F')&~d.air),('thrown',lambda d:d.k.eq('first')&d.E.eq('T')&~d.air),('catch missed',lambda d:d.k.eq('first')&d.E.eq('C')&~d.air),('dropped',lambda d:d.k.eq('first')&d.E.eq('F')&d.air)):
    pl=oa if lab=='dropped' else og; u=cost(b,mm(b),pl(b)); s='  %-14s MLB %.2f (%.2f) x %d = %.0f'%(lab,u[0],u[1],u[2]*f,u[0]*u[2]*f)
    if mm(o).sum(): v=cost(o,mm(o),pl(o)); s+='     ours %.2f (%.2f) x %d = %.0f'%(v[0],v[1],v[2]*fo,v[0]*v[2]*fo)
    print(s)
def hc(d,ev,f0):   # an error on a hit against the same hit without one, same field, bases and outs
    q=d[d.hit&d.pos.notna()].assign(e=ev[d.hit&d.pos.notna()]); q=q[q.e.isin(['single','double','triple'])]; q['pp']=np.where(q.pos<=6,0,1); key=['e','pp','occ','o']; b0=q[~q.k.eq('hit')].groupby(key).w.mean(); z=q[q.k.eq('hit')]; v=z.w.values-b0.reindex(pd.MultiIndex.from_frame(z[key])).values; return ['%s %.2f x %.0f = %.0f'%(n,np.nanmean(v[z.pp==i]),(z.pp==i).sum()*f0,np.nansum(v[z.pp==i])*f0) for n,i in (('had by an infielder',0),('by an outfielder',1)) if (z.pp==i).any()]
print('  on a hit: MLB',hc(b,b.events,f),' ours',hc(o,o.code.map({'1B':'single','2B':'double','3B':'triple'}),fo))
o[['w','runs','occ2','outs2']].to_pickle('/root/w/ow.pkl')
