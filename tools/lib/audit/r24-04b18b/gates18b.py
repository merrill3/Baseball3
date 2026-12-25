# Every gate of 4b18b for some arms, in pairs with r11.   SCR=.. python3 gates18b.py ARM,ARM 901-904
import json,sys,numpy as np; from os import environ; sys.path.insert(0,__file__.rsplit('/',1)[0]); import holes as H
P=environ['SCR']+'/pit/'; a,r=sys.argv[1:3]; x,y=map(int,r.split('-')); S=range(x,y+1)
L=lambda n:[json.load(open(f'{P}{n}-{s}.json'))['line'] for s in S]; b=L('r11'); E=[20,60,75,85,95,100,105,125]; m,G=H.mlb(); gb=lambda d:d[d.la<10]
band=lambda d:np.array([gb(d).hit[(gb(d).ev>=u)&(gb(d).ev<v)].mean() for u,v in zip(E,E[1:])]); line=lambda d:np.array([1000*((d.k==2)&w).mean() for w in(d.pull>=30,d.pull.abs()<30,d.pull<=-30)])
m=m[m.pull.abs()<60]; MB=band(m); ML=line(m)
def say(n,v,lo,hi,f='%.4f'): print('  %-34s'%n,f%v,'in ' if lo<=v<=hi else 'OUT',f'({lo} to {hi})')
for n in a.split(','):
    l=L(n); M=lambda k:np.mean([q[k] for q in l]); d=[p['league.k_pct']-q['league.k_pct'] for p,q in zip(l,b)]; _,f,_=H.load(f'+{n}:{r}'); print(n)
    say('strikeouts, % change in pairs',np.mean(d),-.3,.3,'%+.3f'); print('     its error %.3f'%(np.std(d,ddof=1)/len(d)**.5))
    say('homers a team-game',M('league.hr'),1.104,1.185); say('doubles',M('league.doubles'),1.516,1.642); say('triples',M('league.triples'),.1225,.1513)
    say('hits on grounders',gb(f).hit.mean(),.2633,.2741); bb=band(f)
    print('   by speed (MLB)',' '.join('%.3f(%.3f)%s'%(u,v,'' if abs(u-v)<=.04 else ' OUT') for u,v in zip(bb,MB)))
    q=line(f); print('   doubles by line (MLB, home at the point 507c ruled; the gate):',' '.join('%.1f(%.1f) %+.0f%%%s'%(u,v,100*(u/v-1),'' if abs(u/v-1)<=.15 else ' OUT') for u,v in zip(q,ML)),'| against the brief, 24.8 27.4 9.0:',' '.join('%+.0f%%'%(100*(u/v-1)) for u,v in zip(q,[24.8,27.4,9.0])))
    print('   shown: runs %.3f, average %.4f, walks %.2f, errors %.3f'%tuple(M('league.'+k) for k in('runs','avg','bb_pct','errors')),'| BABIP by kind (grounders, liners, flies, pop-ups):',' '.join('%.0f(%.0f)'%tuple(1000*z.hit[(z.la>=u)&(z.la<v)&(z.k!=4)].mean() for z in(f,m)) for u,v in((-91,10),(10,25),(25,50),(50,91))))
