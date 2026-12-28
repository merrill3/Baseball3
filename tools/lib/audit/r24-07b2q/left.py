# 7b2q: MLB's plays at first with time at second: who, what count, how far, what the words say.   python3 -W ignore left.py > out/left.txt
import pandas as pd,numpy as np,glob
M=pd.read_pickle('/root/w9/M623.pkl'); H=pd.read_pickle('/root/w9/H623.pkl'); L=pd.concat([pd.read_csv(f,low_memory=False,usecols=['game_pk','at_bat_number','balls','strikes','if_fielding_alignment']) for f in glob.glob('/root/w/bip/bip-*.csv')]); L['ab']=L.game_pk*1000+L.at_bat_number; L=L.drop_duplicates('ab').set_index('ab')
M['cnt']=M.ab.map(L.balls).astype(int).astype(str)+'-'+M.ab.map(L.strikes).astype(int).astype(str); M['al']=M.ab.map(L.if_fielding_alignment)
x=M[(M.who=='1')&(M.h_m2>.4)]; f=lambda x:100*(x['first']==1).mean()
print('first alone, over .4 s at second: at first %.1f of %d'%(f(x),len(x)))
for c in ('cnt','outs','pos','al'): print(c,' '.join('%s: %.0f(%d)'%(k,f(g),len(g)) for k,g in x.groupby(c)))
for c in ('cnt',): print(c,'by outs',' '.join('%s: %.0f(%d)'%(k,f(g),len(g)) for k,g in x[x.cnt=='3-2'].groupby('outs')))
print('by the runner\'s speed',' '.join('%s: %.0f(%d)'%(k,f(g),len(g)) for k,g in x.groupby(pd.cut(x.v1,[0,25,26,27,28,29,35]),observed=False)))
y=x[(x['first']==1)]; print('two made',100*y.two.mean(),'| by pos',y.pos.value_counts(normalize=True).round(2).to_dict())
print('feet from second, first out at first, by pos'); q=np.hypot(x.wx,x.wy-127.3); print({p:' '.join('%d:%.0f(%d)'%(a,f(x[(x.pos==p)&q.between(a,a+15)]),((x.pos==p)&q.between(a,a+15)).sum()) for a in range(0,105,15)) for p in (1,3,4,5,6)})
h=H[(H.who=='1')&(H.h_m2>.4)]; q=np.hypot(h.wx,h.wy-127.3); print('ours',{p:' '.join('%d:%.0f(%d)'%(a,f(h[(h.pos==p)&q.between(a,a+15)]),((h.pos==p)&q.between(a,a+15)).sum()) for a in range(0,105,15)) for p in (1,3,4,5,6)})
print('launch: ',' '.join('%s:%.0f'%(k,f(g)) for k,g in x.groupby(pd.cut(x.la,[-91,-40,-25,-15,-5,5,10]),observed=False)))
print('\n'.join(y[y.pos.isin([4,6])].des.sample(8,random_state=2).str[:230])); n=M[(M.who=='1')&(M['first']==0)]; print('none: error in the words %.0f of 100; '%(100*n.des.str.contains('error').mean()),n.pos.value_counts(normalize=True).round(2).to_dict()); print('\n'.join(n[~n.des.str.contains('error')].des.sample(5,random_state=3).str[:200]))
