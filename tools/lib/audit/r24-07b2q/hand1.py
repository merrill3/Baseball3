# python3 -W ignore hand1.py > out/hand.txt
from hand import *; H,M=pair(); H.to_pickle('/root/w9/H623.pkl'); M.to_pickle('/root/w9/M623.pkl')
print('seconds read less true, spread, and share of the true spread read'); [print('  ',t,'%+.3f %.3f of %.3f'%((H['h_'+t]-H[t]).mean(),(H['h_'+t]-H[t]).std(),H[t][H['h_'+t].notna()].std())) for t in T]
print('middle of the seconds read, 10 50 90: first alone'); [print('  ',n,t,np.round(d[d.who=='1']['h_'+t].quantile([.1,.5,.9]).values,2)) for t in ('m1','m2','two2') for n,d in (('MLB',M),('ours',H))]
E2=[-9,-.6,-.4,-.2,0,.2,.4,.6,.8,1.,9]
def tab(D,t,b,q=''):
    for n,d in D: g=pd.cut(d['h_'+t],E2); x=d.groupby(g,observed=False).apply(lambda x:'%3.0f(%d)'%(100*(x['first']==b).mean(),len(x)) if len(x)>19 else '-'); print('  %-5s'%n,' '.join('%9s'%v for v in x))
D=lambda f:[(n,f(d)) for n,d in (('MLB',M),('ours',H))]
print('seconds:',E2); 
for l,t,b,f in (('first alone, to second, by the relay to spare','two2',2,lambda d:d[d.who=='1']),('first alone, to second, by the seconds at second','m2',2,lambda d:d[d.who=='1']),('first alone, not the pitcher','two2',2,lambda d:d[(d.who=='1')&(d.pos>2)]),('12: to second, by the relay','two2',2,lambda d:d[d.who=='12']),('12: to third, by the relay from third','two3',3,lambda d:d[(d.who=='12')&(d.pos==5)]),('12: to third by seconds at third, 3B','m3',3,lambda d:d[(d.who=='12')&(d.pos==5)]),('12: to third by seconds at third, not 3B','m3',3,lambda d:d[(d.who=='12')&(d.pos!=5)]),('123: home by seconds at home','m4',4,lambda d:d[d.who=='123']),('123: home by the relay at second','two2',4,lambda d:d[d.who=='123'])): print(l); tab(D(f),t,b)
print('two made of tries at second, by the relay to spare, first alone'); [print('  ',n,' '.join('%9s'%('%3.0f(%d)'%(100*x.two.mean(),len(x)) if len(x)>19 else '-') for _,x in d[(d.who=='1')&(d['first']==2)].groupby(pd.cut(d[(d.who=='1')&(d['first']==2)].h_two2,E2),observed=False))) for n,d in (('MLB',M),('ours',H))]
print('third baseman, 12, to third by feet from third (cells)'); [print('  ',n,' '.join('%d-%d: %.0f(%d)'%(a,b,100*(x['first']==3).mean(),len(x)) for a,b in ((0,15),(15,25),(25,35),(35,50),(50,99)) for x in [d[(d.who=='12')&(d.pos==5)&np.hypot(d.wx+63.6,d.wy-63.6).between(a,b)]])) for n,d in (('MLB',M),('ours',H))]
