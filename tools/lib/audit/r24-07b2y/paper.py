# 7b2y part 5, on paper only: our own plays, each part's chance set to MLB's in the same cell, each error priced at MLB's or ours. A sum, not a run.   python3 -I -W ignore paper.py > out/paper.txt   (after part2c.py)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib645 import *
b=mlb(); g=pd.read_pickle('/root/w/g.pkl'); O=ours(); o=O[(O.game==0)&(O.foul==0)].copy(); o['w']=pd.read_pickle('/root/w/ow.pkl').w; o['occ']=o.occ.astype(int); NO=(O.game==1).sum(); fo=2430/NO; og=pd.read_pickle('/root/w/g645.pkl'); og['F']=og.k.eq('first')&og.E.eq('F'); og['T']=og.k.eq('first')&og.E.eq('T'); g['F']=g.k.eq('first')&g.E.eq('F')
rn=lambda d,pool,m:(d.w[m].values-d[pool].groupby(['occ','o']).w.mean().reindex(pd.MultiIndex.from_arrays([d.occ[m],d.o[m]])).values).mean()
gp=lambda d:~d.air&(d.pos<=6)&d.k.isna()&~d.hit&(d.made>0); ap=lambda d:d.air&d.k.isna()&~d.hit&(d.made>0); fst=lambda d,k,a:d.k.eq('first')&d.E.eq(k)&(d.air==a)
PM={k:rn(b,(ap if a else gp)(b),fst(b,k[0],a)) for k,a in (('F',False),('T',False),('C',False),('Fair',True))}; PO={k:rn(o,(ap if a else gp)(o),fst(o,k[0],a)) for k,a in (('F',False),('T',False),('Fair',True))}
print('a play, runs: MLB',{k:round(v,3) for k,v in PM.items()},'ours',{k:round(v,3) for k,v in PO.items()})
tot=0; rows=[]
def add(lab,dn,p,on=1): rows.append((lab,dn*fo,dn*fo*p,on)); print('  %-66s errors %+6.0f   runs %+6.0f   a team-game %+.3f'%(lab,dn*fo,dn*fo*p,dn*fo*p/4860))
print('\neach part alone, a league-season (our plays, our own price unless it says)')
# 1 fumbles: position x speed x a man on first
bins=[0,80,95,200]
def cell(d,on): return pd.MultiIndex.from_arrays([d.pos.astype(int),pd.cut(d.ev0.fillna(85),bins,labels=False),on.astype(int)])
r=g.groupby(cell(g,g.on_1b.notna())).F.agg(['sum','size']); mlb_r=(r['sum']/r['size']).clip(0,1); c=cell(og,(og.occ.astype(int)&1)==1); want=mlb_r.reindex(c).fillna(0).values; dF=want-og.F.values
for p in (1,2,3,4,5,6): add('fumbles at MLB\'s rate: '+PN[p],dF[(og.pos==p).values].sum(),PO['F'],0)
up=max(0,1); add('fumbles, all',dF.sum(),PO['F']); add('   only the places where ours has too many',sum(min(0,dF[(og.pos==p).values].sum()) for p in range(1,7)),PO['F'],0); add('   only the places where ours has too few',sum(max(0,dF[(og.pos==p).values].sum()) for p in range(1,7)),PO['F'],0)
# 2 throws by who and base
t=og[og.b.notna()&(og.car==0)]; q=g[g.tb.notna()&(g.tt==g.pos)]; r=q.assign(z=q.k.eq('first')&q.E.eq('T'),m=q.k.eq('first')&q.E.eq('C')).groupby(['pos','tb'])[['z','m']].agg(['sum','size']); 
rt=(r['z']['sum']/r['z']['size']); rm=(r['m']['sum']/r['m']['size']); rt=rt[r['z']['size']>=100]; rm=rm[r['m']['size']>=100]; ix=pd.MultiIndex.from_arrays([t.pos.astype(float),t.b.astype(float)]); w=rt.reindex(ix).values; w=np.where(np.isnan(w),t['T'].values,w); sf=t.code.eq('1B').values; w=np.where(sf,0,w); d=w-t['T'].values; print('  (our throws that got nobody, a hit: %.0f of %.0f a season; no chance is put on them here, their errors are in the infield hits below)'%(sf.sum()*fo,len(t)*fo))
for ba in (1,2,3,4):
    for p in (1,2,3,4,5,6):
        z=((t.pos==p)&(t.b==ba)).values
        if abs(d[z].sum()*fo)>=1: add("wild throws at MLB's rate: %s to %d"%(PN[p],ba),d[z].sum(),PO['T'],0)
add('wild throws, all',d.sum(),PO['T']); m=(np.nan_to_num(rm.reindex(ix).values)*~sf).sum(); add('the catch of a throw missed (MLB\'s price)',m,PM['C'])
# 3 drops by position
a=o[o.k0.eq('a')&o.pos.notna()]; c0=b[b.air&b.pos.notna()&~b.hit&(b.tr|b.E.eq('F'))]; rd=(c0.k.eq('first')&c0.E.eq('F')&(c0.by==c0.pos)).groupby(c0.pos).mean(); add('drops at MLB\'s rate',rd.reindex(a.pos).sum()-a.code.eq('E').sum(),PO['Fair'])
# 4 ends
nF,nT,nD=og.F.sum(),og['T'].sum(),a.code.eq('E').sum()
rows0=len(rows); eF,eT,eD=nF*(PM['F']-PO['F']),nT*(PM['T']-PO['T']),nD*(PM['Fair']-PO['Fair'])
for lab,v in (('where everyone ends: fumbles',eF),('... throws',eT),('... drops',eD)): print('  %-66s errors     +0   runs %+6.0f   a team-game %+.3f'%(lab,v*fo,v*fo/4860))
# 5 on hits
h=lambda D,ev:D[D.hit&D.pos.notna()&D.pos.ge(1)].assign(e=ev)
def hp(D,ev):
    q=D[D.hit&D.pos.notna()].copy(); q['e']=ev.reindex(q.index); q=q[q.e.isin(['single','double','triple'])]; q['pp']=(q.pos>=7)*1; key=['e','pp','occ','o']; base=q[~q.k.eq('hit')].groupby(key).w.mean(); z=q[q.k.eq('hit')]; v=z.w.values-base.reindex(pd.MultiIndex.from_frame(z[key])).values; return {i:np.nanmean(v[(z.pp==i).values]) if (z.pp==i).any() else np.nan for i in (0,1)}
hm=hp(b,b.events); ho=hp(o,o.code.map({'1B':'single','2B':'double','3B':'triple'}))
x=o[o.k0.eq('h')&(o.pos>=7)&o.hit&o.code.isin(['1B','2B','3B'])]; y=b[b.hit&~b.hr&(b.pos>=7)&b.events.isin(['single','double','triple'])]; ry=(y.k.eq('hit')).groupby([y.pos,(y.occ>0)*1]).mean(); want=ry.reindex(pd.MultiIndex.from_arrays([x.pos,(x.occ>0)*1])).sum(); n0=x.k.eq('hit').sum(); on=x.occ>0
sep=[(ry.reindex(pd.MultiIndex.from_arrays([x.pos[s],(x.occ[s]>0)*1])).sum()-x.k.eq('hit')[s].sum()) for s in (~on,on)]; print('  (outfielders on hits: with nobody on %+.0f, with somebody on %+.0f)'%(sep[0]*fo,sep[1]*fo))
print('  outfielders on hits at MLB\'s rate and price: errors %+.0f, runs %+.0f'%((want-n0)*fo,(want*hm[1]-n0*ho[1])*fo)); rh=(want*hm[1]-n0*ho[1])*fo
iy=b[b.hit&(b.pos<=6)&b.events.isin(['single','double','triple'])]; ni=(o.hit&(o.pos.le(6)|o.P.isna())&o.code.eq('1B')).sum(); ri=iy.k.eq('hit').mean(); print('  infield hits at MLB\'s rate (%.1f of 1,000 of %d a season of ours): errors %+.0f, runs %+.0f'%(1000*ri,ni*fo,ni*ri*fo,ni*ri*hm[0]*fo)); ih=ni*ri*hm[0]*fo
A=dict(F=(nF+dF.sum(),PM['F']),T=(nT+d.sum(),PM['T']),C=(m,PM['C']),D=(rd.reindex(a.pos).sum(),PM['Fair']))
new=sum(n*p for n,p in A.values())*fo; old=(nF*PO['F']+nT*PO['T']+nD*PO['Fair'])*fo
print('\nall together: errors that lose the first out %.0f from %.0f (MLB 1,327); runs they cost %.0f from %.0f; on hits %+.0f; in all %+.0f runs a league-season, %+.3f a team-game'%(sum(n for n,p in A.values())*fo,(nF+nT+nD)*fo,new,old,rh+ih,new-old+rh+ih,(new-old+rh+ih)/4860))
bat=(sum(n for n,p in A.values()))*fo; print('  of them the batter charged as on by an error, by the scorer\'s own way (MLB 1,042 of 1,327): %.0f; ours now %.0f'%(bat*1042/1327,(nF+nT+nD)*fo))
