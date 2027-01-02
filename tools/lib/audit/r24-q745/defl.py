import numpy as np,pandas as pd
S='/tmp/claude-0/s/436410762147/scratchpad/v34/sweep745/'; m=pd.read_pickle(S+'low.pkl'); Y=(2024,2025,2026)
two=['grounded_into_double_play','double_play','triple_play','sac_bunt_double_play','strikeout_double_play','sac_fly_double_play']; none=['single','double','triple','home_run','field_error','fielders_choice','catcher_interf']
m['o']=np.select([m.e.isin(two),m.e.isin(none)],[2,0],1); N=len(m)
print('balls',N,'| "deflected by" by events:',m[m.defl].e.value_counts().to_dict())
print('the word by outs made (0,1,2):',{o:int(m.defl[m.o==o].sum()) for o in (0,1,2)})
d=m[m.defl]
print('deflected hits: to an outfielder (of) %d; of those hit_location an infielder/P/C %d, an outfielder %d, none %d'%(d.of.sum(),(d.of&d.man.between(1,6)).sum(),(d.of&(d.man>=7)).sum(),(d.of&(d.man==0)).sum()))
print('  of & man<7: man equals the deflector named %d of %d; by year %s'%((d.of&d.man.between(1,6)&(d.man==d.dfl)).sum(),(d.of&d.man.between(1,6)).sum(),[int((d.of&d.man.between(1,6)&(d.y==y)).sum()) for y in Y]))
i=d[~d.of]; print('deflected, not to an outfielder: %d; events %s'%(len(i),i.e.value_counts().to_dict()))
ih=i[i.hit]; print('  hits among them %d: hit_location = the deflector %d, = the man it went "to" %d, both same %d, neither %d; "to" role found %d; to an infielder %d'%(len(ih),(ih.man==ih.dfl).sum(),(ih.man==ih.to).sum(),((ih.man==ih.dfl)&(ih.man==ih.to)).sum(),((ih.man!=ih.dfl)&(ih.man!=ih.to)).sum(),(ih.to>0).sum(),ih.to.between(1,6).sum()))
print('  those hits by deflector -> hit_location: ',pd.crosstab(ih.dfl,ih.man).to_dict())
# rate per 100 balls by year
f=lambda k:'%.2f (se %.2f; years %s)'%(100*k.mean(),100*np.std([k[m.y==y].mean() for y in Y],ddof=1)/3**.5,' '.join('%.2f'%(100*k[m.y==y].mean()) for y in Y))
print('deflected hits sent to the outfielder, of 100 low balls:',f(m.of&m.man.between(1,6)))
# outs: a field_out with three roles named in its first sentence, the first one the hit_location: a ball off one man to another (no word says so)
fo=m[m.e=='field_out']; print('\nfield outs %d; roles named in first sentence: %s'%(len(fo),fo.nroles.value_counts().sort_index().to_dict()))
t=fo[(fo.nroles>=3)]; print('  three or more roles: first role %s; hit_location equals first role %d of %d'%(t.firstrole.value_counts().sort_index().to_dict(),(t.man==t.firstrole).sum(),len(t)))
for p,n in ((1,'pitcher'),(3,'first'),(4,'second'),(5,'third'),(6,'short')):
    a=m.man==p; b=a&(m.e=='field_out')&(m.nroles>=3)&(m.firstrole==p); h=a&m.hit&~m.of; k=m.of&(m.man==p)
    print('  %s: balls by hit_location %d; one-out plays through a second man (3 roles) %d = %.1f of 100 (years %s); infield hits kept %d; hits the word sends to the outfield %d'%(n,a.sum(),b.sum(),100*b.sum()/a.sum(),' '.join('%.1f'%(100*(b&(m.y==y)).sum()/(a&(m.y==y)).sum()) for y in Y),h.sum(),k.sum()))
# hits to the outfield: what share carry the word, and by hit_location
hs=m[m.hit]; print('\nhits %d: hit_location outfielder %d, infielder/P/C %d, none %d; with the word: OF-located %d, IF-located %d'%(len(hs),(hs.man>=7).sum(),hs.man.between(1,6).sum(),(hs.man==0).sum(),(hs.defl&(hs.man>=7)).sum(),(hs.defl&hs.man.between(1,6)).sum()))
print('hits with hit_location an infielder and first sentence "to" an outfielder but NO word:',int((m.hit&m.man.between(3,6)&(m.to>=7)&~m.defl).sum()),'| with "to" an infielder other than hit_location, no word:',int((m.hit&m.man.between(1,6)&m.to.between(1,6)&(m.to!=m.man)&~m.defl).sum()))
