# 7b2f6g (588): is what's left the backhand? By side (forehand: a right-hander's glove side), 85 up, by our man's seconds to spare (today's legs, door shut): the second at which MLB's lets half by, how many he has with no out near his limit, and the same for an arm of ours, legs and all.   python3 -W ignore back.py ARM-Ez.. [YEARS=2026]
from size import *
def ez(a): O=pd.DataFrame(np.fromfile('/root/w/t/%s.f32'%a,'f4').reshape(-1,28),columns=C); i=O.i.astype(int).values; Z=O[C[20:]].values; return pd.Series(Z[np.arange(len(O)),2*(m.pos.values[i]-3)]).groupby(i).mean().reindex(range(len(m))).values
def half_(x,c='MT'):
    k=(x.e>-.6)&(x.e<.6)&(x.e>-8); X=np.c_[np.ones(k.sum()),x.e[k]]; w=x.w[k].values; y=x[c][k].values; r=minimize(lambda q:np.sum(w*(np.logaddexp(0,X@q)-y*(X@q))),[0.,-5.]).x; return -r[0]/r[1]
e=ez('n4-Ez'); d=m.assign(e=e)[ok]; rows=[('MLB',d)]
for a in V[0:0]: pass
for a in [z for z in Z0 if '=' not in z]: t=T(a); t['e']=np.nan; i=pd.DataFrame(np.fromfile('/root/w/t/%s.f32'%a,'f4').reshape(-1,28),columns=C); ii=i.i.astype(int).values; k=ok[ii]&(i.foul.values==0); t['e']=e[ii[k]]; rows.append((a,t[t.other==0]))
rng=np.random.default_rng(3); print(YR)
for n,x in rows:
    for p,s,nm in ((5,-1,'3B line, backhand'),(5,1,'3B hole, forehand'),(6,-1,'SS hole, backhand'),(6,1,'SS middle, forehand'),(4,-1,'2B middle, backhand'),(4,1,'2B first, forehand')):
        z=x[(x.pos==p)&(s*x.own>3)]; un=z.id.unique(); g={u:v for u,v in z.groupby('id')}; er=np.std([half_(pd.concat([g[u] for u in rng.choice(un,len(un))])) for _ in range(10)]); q=z[(z.e>-.1)&(z.e<.3)]; hv=q[q.MT==0]; b=(lambda y:100*np.average(y.MH,weights=y.w))(hv); print('%-6s %-20s lets half by at %+.3f s (%.3f) | of those he has, -.1 to .3 s to spare, no out %4.1f of 100 (n %d)'%(n,nm,half_(z),er,b,len(hv)))
