# The brief's added gate: of balls hit at 20 to 35 degrees, % foul by exit speed, a foul's speed worked out like a fair ball's; where our fouls come from (straight back, a line, the chance), and the miss of each band.   SCR=../fe RULE=.. python3 foulev15e.py FIT.json ..   [ct=1 off=1: no chance at all]
from sim15e import *; EVB=(60,75,85,92,98,130); G=(79,64,31,19,13); R=json.load(open(os.environ['RULE'])); v=prep(C.rows()); print('%-22s'%'MLB',' '.join('%5.0f'%x for x in G),'| 60-75 75-85 85-92 92-98 98+ mph, % foul')
for f in [a for a in sys.argv[1:] if '=' not in a]:
    p=dict(E0); p.update(json.load(open(f))); o=play(v,p,R)
    for n,w in((os.path.basename(f)[:-5],o['fair']),('  no chance',np.where(o['back'],0,1-o['line']))):
        k=[(o['el']>=20)&(o['el']<35)&(o['ev']>=a)&(o['ev']<b) for a,b in zip(EVB,EVB[1:])]; r=[100*(1-w[m].mean()) for m in k]; tot=sum(m.sum() for m in k)
        print('%-22s'%n,' '.join('%5.1f'%x for x in r),'|',' '.join('%+5.1f%s'%(x-g,'*' if abs(x-g)>6 else ' ') for x,g in zip(r,G)),'| all fouls %.1f'%(100*(1-w.mean())))
    print('   straight back, line, chance',' '.join('%.0f/%.0f/%.0f'%(100*o['back'][m].mean(),100*(o['line'][m]*~o['back'][m]).mean(),100*((1-o['line'][m])*~o['back'][m]*(1-o['ch'][m])).mean()) for m in k),'| share of the balls',' '.join('%.0f'%(100*m.sum()/tot) for m in k),'| miss, in',' '.join('%.1f'%o['b'][m].mean() for m in k))
