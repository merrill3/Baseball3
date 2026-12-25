# Launch of balls in play, 10 degrees at a time, and of fouls, MLB beside played arms and fits.   SCR=.. RULE=.. python3 hist15d.py ARM-SEED,FIT.json,..
import sys,os; from sim15d import *; E=[-91,-40,-20,-10,0,10,20,30,40,50,60,70,91]
def say(n,la,w): h=np.histogram(la,E,weights=w)[0]; print('%-9s'%n,' '.join('%5.1f'%x for x in 100*h/h.sum()),'| spread %.1f'%np.sqrt(np.cov(la,aweights=w)))
print('launch   ',' '.join('%5d'%x for x in E[:-1])); y=pd.read_pickle(S+'/m/sw.pkl'); y=y[y.launch_angle.notna()&y.launch_speed.notna()]; i=y[y.inplay==1]; say('MLB',i.launch_angle.values,np.ones(len(i))); a=abs(np.degrees(np.arctan2(i.hc_x-126.,205.-i.hc_y))); print('  of them caught foul, %:',' '.join('%5.1f'%(100*(a[(i.launch_angle>=u)&(i.launch_angle<v)]>46).mean()) for u,v in zip(E,E[1:])))
q=y[y.whiff!=1]; print('  in play, % of hit with a launch:',' '.join('%5.1f'%(100*q.inplay[(q.launch_angle>=u)&(q.launch_angle<v)].mean()) for u,v in zip(E,E[1:]))); o=None
for f in sys.argv[1].split(','):
    if f.endswith('.json'):
        if o is None: c=C.rows(); R=json.load(open(os.environ['RULE'])); v=prep(c)
        p=d0p(dict(P0)); p.update(json.load(open(f))); o=play(v,p,R); say(os.path.basename(f)[:-5],o['la'],o['fair']); print('  lines keep, chance keeps:',' '.join('%.2f/%.2f'%(1-o['line'][m].mean(),o['ch'][m].mean()) for u,w in zip(E,E[1:]) for m in[(o['la']>=u)&(o['la']<w)]))
        for i,t in enumerate(T): m=o['t']==i; h=np.histogram(o['la'][m],E,weights=o['fair'][m])[0]; k=y[(y.inplay==1)&(y.t==t)].launch_angle; g=np.histogram(k,E)[0]; print('   %s less MLB'%t,' '.join('%+5.1f'%x for x in 100*(h/h.sum()-g/g.sum())))
    else: b=np.fromfile(f'{S}/pit/{f}.bip','<f4').reshape(-1,17); say(f,b[:,1],np.ones(len(b)))
