# 7b2r4 (561), part 2 (a): how hard MLB's outfielders throw on each kind of play, against his arm-strength figure: Savant's own list of throws (fetcharm.sh) by play id, on plays where a runner went and was thrown out (so the throw was at that base) and on the rest.   python3 -W ignore hard61.py
from clock import *; import json,glob
T=pd.DataFrame([(r['play_id'],r['fielder_id'],r['pos'],r['metric']) for f in glob.glob('/root/w/arm/t/*.json') for r in json.load(open(f))],columns='play fid2 pos2 mph'.split()).dropna(); T=T[T.pos2.between(7,9)].drop_duplicates('play')
R=[(x['game_date'],x['entity_id'],x['base_out_text'],x['result'],x['play_id'],x['runner_runs'],x['fielder_runs']) for f in glob.glob('/root/w/br/*.json') for x in json.load(open(f))['data']]
E=pd.DataFrame(R,columns='game_date run sit res play rr fr'.split()).drop_duplicates(['play','run','sit']); print(E.sit.str.slice(0,40).value_counts().to_string())
Kd={'Batter 1B':'b2','Batter 2B':'b3','Runner 1B, Hold 2B':'s13','Runner 2B, Hold 3B':'s2h','Runner 1B, Hold 3B':'d1h','Runner 3B, Fly':'f3h','Runner 2B, Fly':'f2t','Runner 1B, Fly':'f12'}; E['kind']=''
for k,v in Kd.items(): E.loc[E.sit.str.startswith(k),'kind']=v
inv=lambda r:np.select([E.res=='Safe',E.res=='Hold',E.res=='Out'],[1-r/.25,-r/.25,(-r-.75)/.25]); E['pr']=inv(E.rr); E['pf']=inv(-E.fr); E['pp']=(E.pr+E.pf)/2; E['tr']=(E.res!='Hold')*1.
K=pd.read_pickle('/root/w9/k.pkl'); K['game_date']=K.game_date.astype(str); E=E[E.kind!='']; key=['game_date','run','kind','tried']; E['tried']=E.tr
one=lambda d:d[d.groupby(key).run.transform('size')==1]; J=one(K).merge(one(E)[key+['play','pp','pr','pf','res']],on=key); print('joined',J.groupby('kind').size().to_dict(),'of',E.groupby('kind').size().to_dict()); J[['ab','kind','run','play','pp','pr','pf']].to_pickle('/root/w9/pp.pkl')
q=pd.read_pickle('/root/w9/q.pkl'); g=q.assign(d=q.w*q.D,mm=q.w*q.m).groupby(['ab','kind','run'])[['d','mm']].sum().reset_index(); J=J.merge(g,on=['ab','kind','run'],how='left').merge(T,on='play',how='left'); J=J[J.armk.notna()]; J['sh']=J.mph/J.armk; J['got']=J.mph.notna()
f=lambda x:'%4d %s'%(len(x),pc(x.sh)) if len(x)>=15 else '%4d'%len(x)
for k in KIND:
    x=J[J.kind==k]
    if not len(x): continue
    s=x[x.got&(x.fid2==x.fid)]; c=s[s.mm.abs()<.75]; print('%-26s a throw listed on %2.0f of 100 (went %2.0f) | share of his figure 10 25 50 75 90: all %s | thrown out %s | went, close on our clock %s | held, close %s'%(NAME[k],100*x.got.mean(),100*x[x.tried==1].got.mean(),f(s),f(s[s.out==1]),f(c[c.tried==1]),f(c[c.tried==0])))
    for lo,hi in ((100,170),(170,220),(220,260),(260,300),(300,400)): u=c[c.d.between(lo,hi)]; print('      %d to %d ft: %s; the game\'s own share there %.2f'%(lo,hi,f(u),1-(0 if k[0]=='f' else .45)*max(0,1-(lo+hi)/600)))
