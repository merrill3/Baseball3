# 7b2o part 5: the three questions, by counts. python3 -I -W ignore three.py > out/three.txt   (after extract.py, retro.py, ours.py)
import pandas as pd,numpy as np,re,importlib.util as iu,os
H=os.path.dirname(os.path.abspath(__file__))
def mod(n):
    s=iu.spec_from_file_location(n,H+'/'+n+'.py'); m=iu.module_from_spec(s); s.loader.exec_module(m); return m
KD=mod('kinds'); x=pd.read_pickle('/root/w/x.pkl'); K=KD.kinds(x); R=pd.read_pickle('/root/w/o.pkl'); G=x.game_pk.nunique(); GO=(R.e=='end').sum(); f,fo=2430/G,2430/GO; e=x.events.fillna(''); ys=sorted(x.y.unique()); GY=x.groupby('y').game_pk.nunique()
OF=['LF','CF','RF']; INF=['P','C','1B','2B','3B','SS']; POS=INF+OF
x['f1']=x.t.str.extract(r'<(\w+)>')[0]; hit=e.isin(['single','double','triple'])
print('=== A. outs on the bases on hits: who, where, through how many hands (chain after "on the throw,"). MLB plays by year; a league-season')
rows=[]
for k,q in (('B',x.eB),('1',x.e1),('2',x.e2),('3',x.e3)):
    m=hit&(q==0)&~x.t.str.contains('hit by batted'); at={'B':x.aB,'1':x.a1,'2':x.a2,'3':x.a3}[k]
    c=x.t.str.extract(r'\{'+k+r'\} out at (?:b[123]|home)(?: on the throw)?,? ?((?:<\w+> to )*<\w+>)?')[0]
    rows.append(pd.DataFrame({'who':k,'at':at[m],'chain':c[m],'y':x.y[m],'ev':e[m],'bb':x.bb_type[m],'rev':x.t[m].str.contains('overturned'),'t':x.t[m],'des':x.des[m],'fr':m[m].index}))
A=pd.concat(rows); A['f']=A.chain.str.extract(r'^<(\w+)>')[0]; A['n']=A.chain.fillna('').str.count('<'); A['of']=A.f.isin(OF); A.to_pickle('/root/w/outs.pkl')
print(A.groupby(['who','at']).size().mul(f).round(0).unstack().fillna(0).to_string())
print('from the outfield, by field and hands (2 straight, 3 one middleman, 4 and more a rundown or two relays), runners only, to third and home:'); r=A[A.of&(A.who!='B')&(A['at']>=3)]; print(r.groupby(['f','at','n']).size().unstack().fillna(0).astype(int).to_string())
print('the batter:'); r=A[A.of&(A.who=='B')]; print(r.groupby(['ev','f','n']).size().unstack().fillna(0).astype(int).to_string())
print('turned by review, of 100: runners %.1f, batters %.1f'%(100*A.rev[(A.who!='B')].mean(),100*A.rev[(A.who=='B')].mean()))
air=x.bb_type.isin(['line_drive','fly_ball','popup'])
print('\nleft field, hits in the air, a runner put out at home (read below)'); L=A[(A.f=='LF')&(A['at']==4)&(A.who!='B')&A.bb.isin(['line_drive','fly_ball','popup'])]; print(len(L),'in all years;',L.n.value_counts().to_dict(),'who',L.who.value_counts().to_dict()); print('\n'.join('  '+d[:230] for d in L.des.head(45)))
tag=e.isin(['field_out','double_play','sac_fly','sac_fly_double_play','triple_play'])&x.t.str.contains(r'\b(?:flies|lines|pops|sacrifice)')
T=x[tag&(((x.e2==0)&(x.a2==3))|((x.e1==0)&(x.a1==2))|((x.e3==0)&(x.a3==4)))]
print('\nput out advancing after a catch: at second %d, third %d, home %d (three years as fetched)'%(((T.e1==0)&(T.a1==2)).sum(),((T.e2==0)&(T.a2==3)).sum(),((T.e3==0)&(T.a3==4)).sum()))
for b,k in ((3,'2'),(4,'3'),(2,'1')):
    q=T[(T['e'+k]==0)&(T['a'+k]==b)]; n=q.t.str.extract(r'((?:<\w+> to )+<\w+>)')[0].fillna('').str.count('<'); print('  at',b,'hands',n.value_counts().to_dict(),'fielder',q.f1.value_counts().to_dict()); 
print('  at third, read:'); print('\n'.join('  '+d[:230] for d in T[(T.e2==0)&(T.a2==3)].des.head(45)))
print('\n=== B. runners doubled off, by the ball and who caught it, a league-season; and of 1,000 catches with that runner on under two out')
def cross(d,kind,fd,on,off,fa,lab):
    o=[]
    for bb in ('line','fly','popup'):
        for g,ps in (('infield',INF),('outfield',OF)):
            z=[]
            for b in (0,1,2):
                m=(kind==bb)&fd.isin(ps)&((on.astype(int)//(1<<b))%2==1); z+=[off[b][m].sum()*fa,1000*off[b][m].mean() if m.sum() else np.nan]
            o.append((bb+' to the '+g,)+tuple(z))
    print(lab); print(pd.DataFrame(o,columns=['ball','off 1st','/1000','off 2nd','/1000','off 3rd','/1000']).round(1).to_string(index=False))
bk=x.bb_type.map({'line_drive':'line','fly_ball':'fly','popup':'popup','ground_ball':'line'}); c=tag&(x.outs_when_up<2)
cross(x,bk.where(c),x.f1,x.occ,[((x['e%d'%(i+1)]==0)&(x['a%d'%(i+1)]==i+1)) for i in range(3)],f,'MLB')
for y in ys: 
    m=K['runner doubled off after a catch']&(x.y==y); print('  %d: %.0f a league-season, outfielders caught %.0f of them'%(y,m.sum()*2430/GY[y],(m&x.f1.isin(OF)).sum()*2430/GY[y]))
oc=(R.c==1)&(R.outs<2); ok=R.bb.map({'line':'line','ground':'line','fly':'fly','popup':'popup'}).where(oc); rn=R.rn.where(oc)
of=[pd.Series([bool(r) and isinstance(r,list) and r[i]==0 for r in rn],index=R.index) for i in range(3)]; cross(R,ok,R.fd,R.occ,of,fo,'ours (hbf)')
g=[(len(x_['going'])>0) if isinstance(x_,dict) else False for x_ in R.x]; dm=of[0]|of[1]|of[2]; print('ours: of those doubled off, %.0f of 100 had left with the pitch'%(100*np.mean(pd.Series(g,index=R.index)[dm])))
print('\n=== C. errors: who and what, a league-season (MLB by year, all; ours)')
E=x[K['error: batter reaches, a grounder misplayed']|K['error: batter reaches, a ball in the air dropped']|K['error: batter reaches, thrown']|K['error: batter reaches, catch of a throw missed']|K['error: batter reaches, a grounder misplayed by an outfielder']].copy()
E['by']=E.t.str.extract(r'reaches on an? [a-z ]*error by <(\w+)>')[0]; E['what']=np.where(E.t.str.contains('throwing'),'thrown',np.where(E.t.str.contains('missed catch'),'catch',np.where(E.bb_type.eq('ground_ball')|E.by.isna(),'fielded','dropped')))
E['bt']=E.eB.fillna(1); e1=lambda d,i:d['e%d'%i]
print('MLB'); print(E.groupby(['by','what']).size().mul(f).unstack().fillna(0).round(0).reindex(POS).to_string())
O=R[R.code=='E'].copy(); O['what']=np.where([any(q[0]=='throw' for q in z) for z in O.ex],'thrown',np.where([any(q[0]=='field' for q in z) for z in O.ex],'fielded','dropped')); O['by']=O.fd
print('ours'); print(O.groupby(['by','what']).size().mul(fo).unstack().fillna(0).round(0).reindex(POS).fillna(0).to_string())
print('where the batter ends, of 100 (1, 2, 3, 4, out)'); 
for w in ('fielded','thrown','dropped','catch'):
    q=E[E.what==w]; b=q.occ2.where(q.eB.isna(),-1); print('  MLB  %-8s'%w,len(q),[round(100*(q.bt==i).mean(),1) for i in (1,2,3,4,0)],'price %.2f'%q.w.mean())
    q=O[O.what==w]; 
    if len(q): print('  ours %-8s'%w,len(q),[round(100*(q.bt==i).mean(),1) for i in (1,2,3,4,0)],'price %.2f'%q.w.mean())
print('runners behind the ball: bases gained by the man on first, second, third, of 100 (0 or out, 1, 2, 3)')
for w in ('fielded','thrown','dropped'):
    for i in (1,2,3):
        q=E[(E.what==w)&(E.occ//(1<<(i-1))%2==1)]; v=q['e%d'%i].fillna(i); d=v-i; z=O[(O.what==w)&(O.occ//(1<<(i-1))%2==1)]; vo=pd.Series([r[i-1] for r in z.rn])-i
        print('  %-8s from %d: MLB %d'%(w,i,len(q)),[round(100*c) for c in ((d<=0).mean(),(d==1).mean(),(d==2).mean(),(d==3).mean())],'ours %d'%len(z),[round(100*c) for c in ((vo<=0).mean(),(vo==1).mean(),(vo==2).mean(),(vo==3).mean())])
print('errors on a hit, by who (MLB, a league-season)'); h=x[K['error on a hit, an extra base']]; by=h.t.str.extract(r'error by <(\w+)>')[0]; wh=np.where(h.t.str.contains('throwing error'),'thrown',np.where(h.t.str.contains('catch error'),'catch','fielded')); print(pd.crosstab(by,wh).mul(f).round(0).reindex(POS).fillna(0).to_string())
z=R[R.err.notna()&R.code.isin(['1B','2B','3B'])]; print('ours',(z.err.map(lambda q:q['pos']).value_counts()*fo).round(0).to_dict())
al=x.t.str.contains('error by'); P=al.groupby([x.y,x.home_team]).agg(['sum','size']); g2=x.groupby(['y','home_team']).game_pk.nunique(); q=P['sum']/g2; print('\nscorers: errors in the words, a game, by home park: spread between park-years %.3f, by chance %.3f, mean %.3f; the same parks a year on, correlation %s'%(q.std(),np.sqrt((q/g2).mean()),q.mean(),[round(q[a].corr(q[b]),2) for a,b in zip(ys,ys[1:])]))
