# How the miss goes with the bat's rise, depth, height, pitch speed: MLB's (read back from launch, square to the closing path) beside a fit's; fair balls and all balls hit.   SCR=../fo RULE=.. python3 tie15e.py FIT.json
from sim15e import *
d=pd.read_pickle(S+'/m/con.pkl'); d=d[d.y>=2025]; f0=closing(d.release_speed*.915,d.bat_speed,-d.vaa,d.attack_angle); d=d.assign(b=2.7*np.sin(np.clip(np.arcsin(d.D/2.7)-f0,-1.57,1.57)))
p=dict(E0); p.update(json.load(open(sys.argv[1]))); c=C.rows(); v=prep(c); o=play(v,p,json.load(open(os.environ['RULE'])))
wc=lambda x,y,w:(lambda m:m[0,1]/np.sqrt(m[0,0]*m[1,1]))(np.cov(x,y,aweights=w))
def sl(x,y,w,q): # mean of y by bands of x
    k=np.digitize(x,q); return [np.average(y[k==i],weights=w[k==i]) for i in range(len(q)+1)]
one=np.ones(len(o['b']))
for n,W,m in(('fair',o['fair'],d.fair),('all hit',one,d.b<99)):
    x=d[m&d.front.notna()&d.plate_z.notna()]; w=np.where(x.fair,1,1.136); print(n); print('  spread of rise MLB %.2f ours %.2f | of miss %.2f %.2f | miss with rise, by type'%(np.sqrt(np.cov(x.attack_angle,aweights=w)),np.sqrt(np.cov(o['at'],aweights=W)),np.sqrt(np.cov(x.b,aweights=w)),np.sqrt(np.cov(o['b'],aweights=W))),' '.join('%s %.2f/%.2f'%(t,np.corrcoef(x.b[x.t==t],x.attack_angle[x.t==t])[0,1],wc(o['b'][o['t']==i],o['at'][o['t']==i],W[o['t']==i])) for i,t in enumerate(T)))
    for nm,a,b_,q in(('rise -5 0 5 10 15 20',x.attack_angle.values,o['at'],[-5,0,5,10,15,20]),('depth 16 22 26 30 34 38 44',x.front.values,o['dep'],UE),('height 1.5 2 2.5 3 3.5',x.plate_z.values,v['z'],[1.5,2,2.5,3,3.5]),('pitch mph 80 85 90 95',x.release_speed.values,v['vb']/.915,[80,85,90,95])): print('  miss by %-28s'%nm,'MLB',' '.join('%5.2f'%y for y in sl(a,x.b.values,w,q)),'| ours',' '.join('%5.2f'%y for y in sl(b_,o['b'],W,q)))
print('fair miss by type, mean/spread, Savant then ours:',' '.join('%s %.2f/%.2f %.2f/%.2f'%(t,(h*K).sum(),np.sqrt((h*K*K).sum()-(h*K).sum()**2),*(lambda z:(z@K,np.sqrt(z@(K*K)-(z@K)**2)))((lambda g:g/g.sum())(bh({**o,'nb':p['blur']*np.random.default_rng(8).standard_normal(len(one))},o['fair'],o['t']==i)))) for K in[np.arange(-4,5)] for i,t in enumerate(T) for h in[SF[i]/SF[i].sum()]))
