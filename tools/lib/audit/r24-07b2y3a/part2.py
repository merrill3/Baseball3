# 7b2y3a part 2: drops in the air.   python3 -I -W ignore part2.py > out/part2.txt
import sys,os,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib729 import *
from join645 import K
from multiprocessing import Pool
def one(f): return pd.DataFrame([{K[k]:x.get(k) for k in K} for x in json.load(open(f))])
M,O=load(); M=M[~M.bunt].copy(); air=['line','fly','pop']
c=M[M.ball.isin(air)&M.pos.notna()&~M.hit&(M.what.eq('drop')|M.made.gt(0))].copy(); c['D']=c.what.eq('drop')&c.by.eq(c.pos)
Q={}
for a,o in O.items(): z=o[o.k0.eq('a')&(o.foul==0)&o.ball.isin(air)].copy(); z['D']=z.what.eq('drop'); P=np.array(z.p.tolist(),float); s=np.array(z.st.tolist(),float); z['ft']=np.hypot(*(P-s).T); Q[a]=z
print('\nA. Dropped, of 1,000 balls in the air caught or dropped (error) [years]; drops a season')
for n,q,bb in [(PN[p],[p],air) for p in (1,2,3,4,5,6,7,8,9)]+[(t+' '+b,q,[b]) for t,q in (('infield',[1,2,3,4,5,6]),('outfield',[7,8,9])) for b in air]+[('infield',[1,2,3,4,5,6],air),('outfield',[7,8,9],air)]:
    d=c[c.pos.isin(q)&c.ball.isin(bb)]; print('%-14s MLB %s'%(n,rate(d,d.D)),' %.0f a season'%(d.D.sum()*2430/M.game_pk.nunique()))
    for a in Q: z=Q[a][Q[a].pos.isin(q)&Q[a].ball.isin(bb)]; print('%14s %s'%(a,rate(z,z.D)),' %.0f'%(z.D.sum()*2430/O[a].game_pk.nunique()))
with Pool(4) as p: t=pd.concat(p.map(one,sorted(glob.glob('/root/w/oaa/*.json')),chunksize=4),ignore_index=True)
for k in t.columns.difference(['stand','way']): t[k]=pd.to_numeric(t[k],errors='coerce')
M['mo']=M.game_date.str[5:7].astype(int); M['ev0']=M.launch_speed; M['mph']=np.floor(M.ev0+.5); M['home']=(M.h==0)*1; M['hit']=M.hit*1; q=M[M.pos.between(3,9)&M.mph.notna()&M.events.ne('home_run')]
for p in range(3,10): m=q.pos.eq(p); q.loc[m,'fid']=q.loc[m,'fielder_%d'%p]
key='y mo fid pos stand hit mph home'.split(); u=lambda d:d[~d.duplicated(key,keep=False)]; j=u(q).merge(u(t),on=key,how='inner')
j=j[j.ball.isin(air)&j.hit.eq(0)&(j.what.eq('drop')|j.made.gt(0))].copy(); j['D']=j.what.eq('drop')&j.by.eq(j.pos)
print('\nB. Tracked plays that answer one to one: %d balls, %d drops; a drop weighs by what the join keeps'%(len(j),j.D.sum()))
def W(ps):
    d=c[c.pos.isin(ps)]; x=j[j.pos.isin(ps)]; return (d.D.sum()/max(1,x.D.sum()))/((~d.D).sum()/max(1,(~x.D).sum()))
def jr(x,r): k=x.D.sum()*r; n=(~x.D).sum()+k; yy=[1000*z.D.sum()*r/max(1,(~z.D).sum()+z.D.sum()*r) for _,z in x.groupby('y')]; return '%.1f (%.1f) [%s] drops %d'%(1000*k/max(n,1),max(1000*np.sqrt(max(x.D.sum(),1))*r/max(n,1),np.std(yy,ddof=1)/np.sqrt(len(yy)) if len(yy)>1 else 0),' '.join('%.1f'%v for v in yy),x.D.sum())
for n,ps in (('outfield',[7,8,9]),('infield',[3,4,5,6])):
    r=W(ps); x=j[j.pos.isin(ps)]; print(n,'(weight %.2f)'%r)
    for a,b in ((0,20),(20,40),(40,60),(60,80),(80,150)): z=Q['joined'][Q['joined'].pos.isin(ps)&Q['joined'].ft.between(a,b,inclusive='left')]; print('  ran %d to %d ft: MLB %s | joined %.1f of %d'%(a,b,jr(x[x.ft.between(a,b,inclusive='left')],r),1000*z.D.mean(),len(z)))
    for a,b in ((0,.5),(.5,.8),(.8,.95),(.95,.99),(.99,1.01)): print('  catch chance %g to %g: MLB %s'%(a,b,jr(x[x.esr.ge(a)&x.esr.lt(b)],r)))
z=Q['joined']; print('\nC. ours by hang, of 1,000'); 
for a,b in ((0,2),(2,4),(4,5),(5,9)): v=z[z.t.between(a,b,inclusive='left')]; print('  %d to %d s: %.1f of %d'%(a,b,1000*v.D.mean(),len(v)))
print('  hard (under .35 s to spare): drops %d of %d; easy %d of %d'%(z[z.hard==1].D.sum(),(z.hard==1).sum(),z[z.hard==0].D.sum(),(z.hard==0).sum())); print('  the tracked file\'s own fields that speak of time:',[k for k in json.load(open(sorted(glob.glob('/root/w/oaa/*.json'))[0]))[0] if re.search('hang|time|opportun|air',k)])
