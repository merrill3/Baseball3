# 7b2r (549), Part 1.2: Savant's extra-bases plays, 2021 to 2026: every play on its page (no join needed). Its estimate is how often an average runner TRIES there (its page: "est rate att"), not his chance to be safe; so the chance is read from the ones who tried: how many were out. By steps of ten, by outs. python3 -W ignore savant49.py
import pandas as pd,numpy as np,json,glob
R=[]
for f in glob.glob('/root/w/br/*.json')+glob.glob('/root/w21/br/*.json'):
    for x in json.load(open(f))['data']: R.append((x['game_date'],x['entity_id'],x['base_out_text'],x['runner_runs'],x['fielder_runs'],x['result'],x['play_id']))
E=pd.DataFrame(R,columns='game_date run sit rr fr res play'.split()).drop_duplicates(['play','run','sit']); inv=lambda r:np.select([E.res=='Safe',E.res=='Hold',E.res=='Out'],[1-r/.25,-r/.25,(-r-.75)/.25]); E['pr']=inv(E.rr); E['pf']=inv(-E.fr); E['pp']=(E.pr+E.pf)/2; E['tr']=(E.res!='Hold')*1.; E['out']=(E.res=='Out')*1.; E['y']=E.game_date.str[:4].astype(int); E.to_pickle('/root/w9/E.pkl')
b=[-9,.03,.1,.2,.3,.4,.5,.6,.7,.8,.9,.97,9]
for s,g in E.groupby('sit'):
    print('\n== %s: plays %d, tried %.1f, out of 100 tries %.1f'%(s,len(g),100*g.tr.mean(),100*g[g.tr==1].out.mean())); k=pd.cut(g.pp,b)
    print('  estimate     '+' '.join('%8s'%('%.0f-%.0f'%(100*max(0,b[i]),100*min(1,b[i+1]))) for i in range(len(b)-1)))
    f=lambda n,h:print('  %-13s'%n+' '.join('%8s'%x for x in h)); G=[g[k==c] for c in k.cat.categories]; f('plays',[len(x) for x in G]); f('tried',['%.0f'%(100*x.tr.mean()) if len(x) else '.' for x in G])
    f('out of tries',['%.1f'%(100*x[x.tr==1].out.mean()) if (x.tr==1).sum()>=25 else '.' for x in G]); f('  error',['%.1f'%(100*(x[x.tr==1].out.mean()*(1-x[x.tr==1].out.mean())/max(1,(x.tr==1).sum()))**.5) if (x.tr==1).sum()>=25 else '.' for x in G])
    for n,q in (('  2021-23',E.y<2024),('  2024-25',E.y.isin([2024,2025])),('  2026',E.y==2026)): f(n,['%.0f/%.0f'%(100*x[q[x.index]].tr.mean(),100*x[q[x.index]&(x.tr==1)].out.mean()) if (q[x.index]&(x.tr==1)).sum()>=25 else '.' for x in G])
