# 7b2f6h (594), 3: which low balls have no row in Savant's list of infield plays (joined, weighted up to all of Savant's), stopped and through, by exit speed and by direction; then what losing the balls through FARTHEST from a man does to the charge-free tie in our plays, where the true tie is nothing.   python3 -W ignore gone.py [YEARS=2026]
from lean3 import *
a=mlbplays(YR); a['ab']=a.game_pk*1000+a.at_bat_number; a=a.drop_duplicates('ab').set_index('ab'); x=q[q.y.isin(YR)&(q.home!=9)&(q.home_team!='COL')&(q.la<10)].copy(); x['thru']=(x.hit>0)&(x.hit_location>=7); x['own']=[any(np.round(z) in SH[p,r] for p in (5,6,4)) for z,r in zip(x.q,x.R)]; x['n1']=x.index.isin(a.index)*1.; x['nw']=a.w.reindex(x.index).fillna(0).values
print('\n=== 3. rows'); print('low balls %d; joined %.1f of 100, weighted %.1f'%(len(x),100*x.n1.mean(),100*x.nw.mean())); B_=[20,70,80,88,95,102,125]
for nm,k in (('all',x.own|True),('in the directions that are one man\'s',x.own)):
    for t in (False,True): print('  %-36s %-8s'%(nm,'through' if t else 'stopped'),' | '.join('%d-%d n %d joined %.2f weighted %.2f'%(l,h,len(z),z.n1.mean(),z.nw.mean()) for l,h in zip(B_,B_[1:]) for z in [x[k&(x.thru==t)&x.ev.between(l,h,inclusive='left')]] if len(z)>30))
def through(d,p,R): z=own(d,p,R); return 100*np.average(z.thru,weights=W_(z))
print('through of 100 in his own directions, by pitch files / among Savant\'s rows / ours:')
for p,R in G: z=x[(x.R==R)&np.round(x.q).isin(SH[p,R])]; print('  %s v %s  %.1f / %.1f / %.1f'%(PN[p],'LR'[R],100*z.thru.mean(),through(M,p,R),through(O['ours by direction'],p,R)))
print('=== 4. ours with balls through lost, the farthest from the man first, so many of 100 of them; the tie, rule held: all and past 95 mph, stopped, through')
d=O['ours by direction']; asid=np.abs(d.g-d.ds)
def lose(s,rnd=False):
    r=np.random.default_rng(7); k=np.ones(len(d),bool)
    if s:
        v=asid+(r.normal(0,1.5,len(d)) if not rnd else r.uniform(0,1e6,len(d)))
        for p,R in G:
            m=((d.pos==p)&(d.R==R)&d.thru&np.round(d.g).isin(SH[p,R])).values
            if m.sum()>20: k&=~(m&(v.values>np.quantile(v.values[m],1-s)))
    return d[k]
FF=(('all',lambda z:z),('past 95',lambda z:z[z.ev>95]),('to 80',lambda z:z[z.ev<80]),('stopped',lambda z:z[~z.thru]),('through',lambda z:z[z.thru]))
def line(d): return '\n'.join('      %-8s %s'%(t,' | '.join('%+.3f (%.3f)'%reg(z,z.ds.values,rule(z),W_(z)) if len(z)>150 else '-' for p,R in G for z in [f(own(d,p,R))])) for t,f in FF)
print('  MLB\n'+line(M))
for s,r in ((0,0),(.1,0),(.2,0),(.3,0),(.2,1)): print('  ours less %.0f%s\n%s'%(100*s,' at random' if r else '',line(lose(s,r))))
