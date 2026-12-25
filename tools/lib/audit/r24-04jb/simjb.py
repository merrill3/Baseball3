# sim15e.py with the joint build's loss off the centre: the collision's own under the ball, one more loss over it (lever04jb.py's edge), no loss by type; fitted on MLB's exit speed by launch less the bat's angle, 5 25 50 75 95th (evu.py).
#   SCR=../fo RULE=rule8.json python3 simjb.py show FIT.json [key=value ..]  |  fit OUT.json START.json [key=value ..: held]
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../r24-04b15e']; import sim15e as E; from sim15e import *
EB=[-95,-60,-45,-30,-20,-10,0,10,20,30,40,50,60,70,95]; EQ=[5,25,50,75,95]; EU=float(os.environ.get('EU',.6))
def mev():
    f=S+'/m/evu.pkl'
    if os.path.exists(f): return pd.read_pickle(f)
    d=pd.read_pickle(S+'/m/con.pkl'); d=d[d.fair]; u=(d.launch_angle-d.attack_angle).values; e=d.launch_speed.values; r=(np.array([np.percentile(e[(u>=a)&(u<b)],EQ) for a,b in zip(EB,EB[1:])]),np.histogram(u,EB)[0]/len(u)); pd.to_pickle(r,f); return r
def oev(o): return np.array([wq(o['ev'][m],o['fair'][m]+1e-9,EQ) for a,b in zip(EB,EB[1:]) for m in[(o['rel']>=a)&(o['rel']<b)]]),np.histogram(o['rel'],EB,weights=o['fair'])[0]/o['fair'].sum()
import inspect; src=inspect.getsource(E.play).replace("keep=1-np.minimum(.95,v['sq']*p['lk']*np.exp(np.array(p['ls'])[t])*(1-np.minimum(1,e/e0))*np.where(b<0,1+p['over'],1))","keep=(1-np.minimum(.95,v['sq']*p['lk']*(1-np.minimum(1,e/e0))**p['lp']))*np.where(b<0,1-np.minimum(p['em'],v['sq']*p['eo']*np.maximum(-b,0)**p['ep']),1)"); assert "p['eo']" in src
if __name__=='__main__' or 1: exec(src,E.__dict__); play=E.play
E0.update(eo=.11,ep=1.2,em=.17,lp=1.)
OFF=float(os.environ.get('OFF',0)); WQ=np.array([float(x) for x in os.environ.get('WQ','.6 1 1.4 1 .6').split()])   # OFF: how much softer a ball is played than told (mph)
def costjb(o,M): o={**o,'ev':o['ev']-OFF}; q,w=oev(o); Q_,W=mev(); g=(q-Q_)**2; return E.cost(o,M)+EU*(np.sqrt(W/W.sum())[:,None]*np.minimum(g,150)*WQ).sum()
def evshow(o):
    q,w=oev(o); Q_,W=mev(); print('exit speed by launch less bat, 5 25 50 75 95th, MLB | ours | share MLB ours')
    for a,b,x,y,u,z in zip(EB,EB[1:],Q_,q,W,w): print('%4d %4d'%(a,b),' '.join('%5.1f'%k for k in x),'|',' '.join('%5.1f'%k for k in y),'| %4.1f %4.1f'%(100*u,100*z))
DF=os.environ.get('DF','A gl gq').split(); DS=dict(A=2.,gl=.08,gq=1.5,B0=.1,s0=.8,sl=.8,kk=2.)
def dcost(o): D=D15.mdir(); q,g,a,b=D15.dgap(o); n=D['n']/D['n'].sum(); return (n[:,None]*(q-D['Q'])**2).sum()+.1*(a-D['p15'])**2+.1*(b-D['o15'])**2
def refdir(v,p,R,n=60):
    y,b=C.nm(lambda y:dcost(play(v,p,{**R,**dict(zip(DF,y))})),[R[k] for k in DF],[DS[k] for k in DF],n); return {**R,**{k:round(float(a),3) for k,a in zip(DF,y)}},b
def told(o):
    N,r=D15.table(); k=D15.ix(o['ev'],o['la'],o['pull']); w=o['fair']; pr=lambda R:np.where(N[k]>0,R[k]/np.maximum(N[k],1),0); h,d=pr(r[0]),pr(r[1]); s=(o['la']>=20)&(o['la']<=35); p=o['pull']; print('TOLD homers %.2f doubles %.2f for 100, by side at 20 to 35:'%(100*(w*h).sum()/w.sum(),100*(w*d).sum()/w.sum()),' '.join('%.1f'%(100*(w*h*m).sum()/(w*m).sum()) for a,b in((-46,-15),(-15,15),(15,25),(25,46)) for m in[s&(p>=a)&(p<b)]),'| 20 to 35 %.1f, 10 to 20 %.1f %%'%(100*(w*s).sum()/w.sum(),100*(w*(o['la']>=10)*(o['la']<20)).sum()/w.sum()),'| 50+ %.2f'%(100*(w*(o['la']>=50)).sum()/w.sum()))
def all_(o,p,M,v): missrows(o,p); short(o); show(o,M); evshow(o); told(o)
if __name__=='__main__':
    R=json.load(open(os.environ['RULE'])); c=C.rows(); M=C.mlb(); p=dict(E0); held={k:float(x) for k,_,x in(a.partition('=') for a in sys.argv[3:] if '=' in a)}; src=sys.argv[2] if sys.argv[1]=='show' else sys.argv[3]; p.update(json.load(open(src))); p.update(held)
    if os.path.exists(src+'.rule'): R=json.load(open(src+'.rule'))
    if sys.argv[1]=='show': v=prep(c); solve(v,p,R) if 'solve' in os.environ else 0; o=play(v,p,R); all_(o,p,M,v) if 'all' in os.environ else (short(o),evshow(o),told(o)); sys.exit()
    F=[k for k in os.environ.get('F','bl bp tl b0 bw bp4 eo ep em lk lp').split() if k not in held]; ST=dict(bl=.03,bp=.3,tl=.01,b0=.2,bw=.3,bp4=1,asd=.6,c1=.08,eo=.03,ep=.3,em=.04,lk=.1,lp=.12); v=prep(c.iloc[:int(os.environ.get('N',14000))])
    def f(y):
        q={**p,**dict(zip(F,y))}
        if not .3<q['bw']<6 or not 1<q['bp4']<20 or q['asd']<2 or q['eo']<0 or not .2<q['ep']<5 or not .3<q['lp']<2 or q['lk']<.1 or not .02<q['em']<.6 or q['bp']<.5: return 1e9
        return costjb(play(v,q,R),M)
    n=int(os.environ.get('IT',90))
    for r in range(2):
        solve(v,p,R,n=4)
        if 'DIR' in os.environ: R,b=refdir(v,p,R)
        y,b=C.nm(f,[p[k] for k in F],[ST[k]*(1 if r==0 else .4) for k in F],n); p.update({k:round(float(a),4) for k,a in zip(F,y)})
    v=prep(c); solve(v,p,R); R,b=refdir(v,p,R,40) if 'DIR' in os.environ else (R,0); json.dump(R,open(sys.argv[2]+'.rule','w')); print('rule',R,'%.2f'%b); json.dump(p,open(sys.argv[2],'w'),indent=0); o=play(v,p,R); print('cost %.1f'%costjb(o,M),{k:p[k] for k in F+['md','sb','c1']}); all_(o,p,M,v)
