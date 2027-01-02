# Q1: how deep short and second stand with a runner on third, under 2 out. My own reader. Counts and shares only.
import numpy as np,pandas as pd
j=pd.read_pickle('/root/w/v756in/j_mine.pkl'); b=pd.read_pickle('/root/w/v756in/bip_mine.pkl')
j=j.merge(b[['game_pk','at_bat_number','occ','outs_when_up','home_team','inning','bat_score','fld_score','bunt','air_w']],on=['game_pk','at_bat_number'])
j=j[(j.home_team!='COL')&(j.launch_angle<10)&~j.bunt]; print('joined, not Denver, launch under 10, no bunt by the words:',len(j),'| two men for one ball',(j.n>1).sum()); j=j[j.n==1].copy()
j['outs']=j.outs_when_up; j['diff']=j.fld_score-j.bat_score
j['d']=np.hypot(j.sx+7,j.sy-7); j['dp']=np.hypot(j.sx+7,j.sy-6.5)   # mine; the packet's
e=j[j.occ==0]; line={(p,s):np.percentile(e[(e.pos==p)&(e.stand==s)].dp,2) for p in (3,4,5,6) for s in 'RL'}; print('the packet\'s back line (2nd of 100 of nobody-on depth), by fielder and batter side:',{k:round(v,1) for k,v in line.items()})
j['line']=[line[p,s] for p,s in zip(j.pos,j.stand)]; j['under']=j.dp<j.line-1e-6
j['atp']=np.where(j.dp<118,'in',np.where(j.under,'half','back'))
j.to_pickle('/root/w/v756in/t_mine.pkl')
m=j[j.pos.isin((4,6))&(j.occ>=4)&(j.outs<2)].copy(); e=j[j.pos.isin((4,6))&(j.occ==0)]
print('short and second, runner on third, under 2 out:',len(m),'| by result class',m.cls.value_counts().to_dict(),'| nobody on',len(e))
ST={4:'third alone',6:'second and third',5:'first and third',7:'loaded'}; Y=(2024,2025,2026)
print('\nDEPTHS (ft from the point of home plate to the square\'s centre), plays by 5 ft from 95 to 160:  '+' '.join('%4d'%v for v in range(95,160,5)))
H=lambda x:' '.join('%4.1f'%(100*v/max(len(x),1)) for v in np.histogram(x,np.arange(95,165,5))[0])
print('  nobody on              %6d | %s'%(len(e),H(e.d)))
for o in ST:
    for u in (0,1): x=m[(m.occ==o)&(m.outs==u)]; print('  %-16s %d out %5d | %s'%(ST[o],u,len(x),H(x.d)))
print('\nDECILES of depth (10 20 ... 90), then share under 100 ft and past 160')
D=lambda x:' '.join('%5.1f'%v for v in np.percentile(x,range(10,100,10)))
print('  nobody on              %6d | %s'%(len(e),D(e.d)))
for o in ST:
    for u in (0,1): x=m[(m.occ==o)&(m.outs==u)]; print('  %-16s %d out %5d | %s'%(ST[o],u,len(x),D(x.d)))
for g,occ in (('third alone; second and third',(4,6)),('first and third',(5,)),('loaded',(7,))):
    x=m[m.occ.isin(occ)]; print('  %-30s %5d | %s'%(g,len(x),D(x.d)))
print('\nDISTINCT DEPTHS with their share, runner on third under 2 out (all states) and nobody on: depth: share of 100 with a runner on third | nobody on')
a=m.d.round(1).value_counts(normalize=True).sort_index(); c=e.d.round(1).value_counts(normalize=True).sort_index()
for v in sorted(set(a.index)|set(c.index)):
    if a.get(v,0)>=.004 or c.get(v,0)>=.004: print('   %6.1f: %5.1f | %5.1f'%(v,100*a.get(v,0),100*c.get(v,0)))
def cls(x,cut,hcut): return np.where(x.d<cut,2,np.where(x.d<hcut,1,0))
def tab(nm,f):
    print('\n'+nm+': plays | in [2024 2025 2026] (error) | half way [years] | back')
    for o in ST:
        for u in (0,1):
            x=m[(m.occ==o)&(m.outs==u)]; c=f(x); p=(c==2).mean(); er=100*max((p*(1-p)/len(x))**.5,np.std([(c[x.y.values==y]==2).mean() for y in Y],ddof=1)/3**.5)
            print('  %-16s %d out %4d | in %5.1f [%s] (%.1f) | half %5.1f [%s] | back %5.1f'%(ST[o],u,len(x),100*p,' '.join('%3.0f'%(100*(c[x.y.values==y]==2).mean()) for y in Y),er,100*(c==1).mean(),' '.join('%3.0f'%(100*(c[x.y.values==y]==1).mean()) for y in Y),100*(c==0).mean()))
    x=m[m.occ==7]; c=f(x)
    for n2,k in (('loaded, ahead by 3 or more',x['diff']>=3),('loaded, level, 7th on',(x['diff']==0)&(x.inning>=7)),('loaded, behind 1 or 2, 7th on',x['diff'].between(-2,-1)&(x.inning>=7))):
        print('  %-30s %4d | in %5.1f (%d plays in) | half %5.1f | back %5.1f'%(n2,k.sum(),100*(c[k.values]==2).mean(),(c[k.values]==2).sum(),100*(c[k.values]==1).mean(),100*(c[k.values]==0).mean()))
tab('THE PACKET\'S RULE by my reader (in: under 118 ft; half way: 118 to its back line; back: the line and past; depth with y less 6.5)',lambda x:np.where(x.dp<118,2,np.where(x.under,1,0)))
tab('MINE (in: under 118 ft; half way: 118 to under 135; back: 135 and past; depth with y less 7)',lambda x:cls(x,118,135))
for cut in (115,121): tab('MINE with the in line at %d ft (3 ft %s)'%(cut,'nearer home' if cut<118 else 'farther'),lambda x,cut=cut:cls(x,cut,135))
for cut in (112,125): tab('the in line at %d'%cut,lambda x,cut=cut:cls(x,cut,135))
# the packet's half way, split by my 135 ft line
x=m; hp=(x.atp=='half'); print('\nThe packet\'s HALF WAY plays, by state: plays, share of them standing 135 ft or deeper (one square from the back spot), median depth')
for o in ST:
    for u in (0,1): k=x[(x.occ==o)&(x.outs==u)&hp]; print('  %-16s %d out %4d | 135 ft or deeper %5.1f of 100 | median %.1f'%(ST[o],u,len(k),100*(k.d>=135).mean(),k.d.median()))
k=e.assign(a=np.where(e.dp<118,'in',np.where(e.under,'half','back'))); print('  nobody on: the packet\'s rule gives in %.1f, half way %.1f, back %.1f of 100 | mine in %.1f, half %.1f'%(100*(k.a=='in').mean(),100*(k.a=='half').mean(),100*(k.a=='back').mean(),100*(e.d<118).mean(),100*((e.d>=118)&(e.d<135)).mean()))
for occ,nm in ((1,'first only'),(2,'second only'),(3,'first and second')):
    k=j[j.pos.isin((4,6))&(j.occ==occ)&(j.outs_when_up<2)]; print('  %s, under 2 out (%d): packet rule in %.1f, half way %.1f | mine in %.1f, half %.1f, 135+ %.1f'%(nm,len(k),100*(k.atp=='in').mean(),100*(k.atp=='half').mean(),100*(k.d<118).mean(),100*((k.d>=118)&(k.d<135)).mean(),100*(k.d>=135).mean()))
