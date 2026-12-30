# 7b2u20 steps 3 and 4 (plan.md).   python3 -W ignore read689.py > out/read.txt
from lib689 import *; from concurrent.futures import ProcessPoolExecutor as P4
F4=[S12[:4],S12[4:8],S12[8:]]; err=json.load(open('/root/w/err689.json')); s=Side('e4',S12); BE=rows30('e4',S12); BB=bands('e4',S12); e=w=o=None
def one(a):
    k,ft,whole=a; rng=np.random.default_rng(68900+k); r=s.draw(e,w,o,rng); return [rowsof([r[y] for y in S],ft,rng) for S in ([S12] if whole else [])+F4]
def show(n,r,extra=()):
    f,p2,p3=judge(r,err); print('  %s: past two %d, past three %d, (a) %s: '%(n,p2,p3,'yes' if p2<=3 and p3==0 else 'NO')+'; '.join('%s %.2f for %.2f (%+.1f)'%(k.strip(),r[k],RL[k][0],f[k]) for k in J if abs(f[k])>(1.5 if n=='twelve' else 2) or (n=='twelve' and k.startswith('gain on tries')))); return f
base=None
for nm in ('e4','point','nohold'):
    l=lev5('e4') if nm=='e4' else json.load(open(HD+'/out/%s.json'%nm)); held=nm=='point'; e,w=s.run(l); o=s.out(e,w,l,held)
    m=np.average(e['d'],weights=w); print('%s: coin %.4f, level %.4f, hand %s, cost %.4f, habit %.4f; width %.2f; tries %.0f a season; caught %.1f'%(nm.upper(),l['after'][0],l['level'][0],[[round(x,4) for x in q] for q in l['when']['hand']],l.get('leftCost',0),l['habit'],width(e['d'],o,m,w)[1],w.sum()*KAP/12,100*np.average(o,weights=w)))
    N=40 if nm=='e4' else 100
    with P4(4) as p: Q=list(p.map(one,[(k,l['feet'],k<40) for k in range(N)]))
    whole=pd.DataFrame([q[0] for q in Q[:40]]).mean(); fs=[pd.DataFrame([q[i-3] for q in Q]) for i in range(3)]
    if nm=='e4': base={k:BE[k][0]-whole[k] for k in J}; print('  control: '+'; '.join('%s emulated %.2f, played %.2f (%+.1f played errors)'%(k.strip(),whole[k],BE[k][0],-base[k]/max(BE[k][1],1e-9)) for k in J if abs(base[k])/max(BE[k][1],1e-9)>2)); continue
    show('twelve',whole); c={k:whole[k]+base[k] for k in J}; show('twelve, carried (no verdict)',c)
    b=who_goes(s.A,w,KAP,s.nc); g={'caught':(whole['caught'],0),'habit':(whole['habit'],0),'tries against, left over right':(whole['tries against, left over right'],0),**{'tries, '+x:(b['band %d'%i],BB['tries, '+x][1]*3**.5) for i,x in enumerate(BANDS)}}
    print('  guards: '+'; '.join('%s %.2f for %.2f (%+.1f)'%(k,v[0],RL[k][0],(v[0]-RL[k][0])/np.hypot(RL[k][1],v[1] or err[k])) for k,v in g.items())); print('  runners of 100 chances: '+' '.join('%s %.2f'%(k,v) for k,v in b.items() if k.startswith('runner')))
    h=s.hands(e,w,o); print('  by hand, MLB lead -.23 (.03) release +.26 (.07) gain -.01 (.12) feet -.58 (.08) caught -4.2 (.8): '+'; '.join('%s %+.2f'%z for z in h.items()))
    print('  caught -4 to +6: '+' '.join('%.1f/%.1f'%(whole['caught, %+d ft from the mean'%q],RL['caught, %+d ft from the mean'%q][0]) for q in (-4,-2,0,2,4,6)))
    for S,f in zip(F4,fs):
        show('%d to %d'%(S[0],S[-1]),f.mean()); z=[judge(r,err)[1:] for _,r in f.iterrows()]; ok=[a<=3 and b==0 for a,b in z]; gc=[abs(r['caught']-RL['caught'][0])/np.hypot(RL['caught'][1],err['caught'])<=3 for _,r in f.iterrows()]
        off=pd.DataFrame([judge(r,err)[0] for _,r in f.iterrows()]); worst=(off.abs()>2).mean().sort_values(ascending=False)[:4]; print('     rule met %d of %d draws (caught guard too: %d); past three in any %d; most often past two: %s'%(sum(ok),len(ok),sum(a and b for a,b in zip(ok,gc)),sum(b>0 for a,b in z),', '.join('%s %.0f%%'%(k.strip(),100*v) for k,v in worst.items())),flush=True)
