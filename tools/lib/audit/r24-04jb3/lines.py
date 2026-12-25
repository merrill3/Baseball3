# 512's totals and the double plays of played arms.   SCR=.. python3 lines.py ARM:901,902 ..
import json; from dp import *
for a in sys.argv[1:]:
    n,s=a.split(':'); l=[json.load(open(f'{S}/pit/{n}-{i}.json'))['line'] for i in s.split(',')]; M=lambda k:np.mean([q['league.'+k] for q in l]); d,G=ours(a); w=lambda x,u,v:'%.4f%s'%(x,'' if u<=x<=v else ' OUT'); g=d[d.la<10]; h=g.k.isin(['1B','XB']).mean(); dp=(d.k=='DP').sum()/G; x=(d.k=='xDP').sum()/G; f=d[d.la>=0]
    print(n,s,'| homers',w(M('hr'),1.104,1.185),'doubles',w(M('doubles'),1.516,1.642),'triples',w(M('triples'),.1225,.1513),'hits on grounders',w(h,.2633,.2741),'| double plays %s: grounders %.3f, doubled off %.3f'%(w(dp+x,.70,.78),dp,x),'| runs %.3f average %.4f K %.2f errors %.3f'%(M('runs'),M('avg'),M('k_pct'),M('errors')))
