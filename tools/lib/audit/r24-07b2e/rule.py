# Part 1.12: 7b2a's rule (map7.py) refitted with the tilt of the bat, fair and foul together, the share that glances away free. Fitted on 2024-25, read on 2026.   IT=800 python3 rule.py NAME PART,PART..   -> /root/w/rule-NAME.json
#   tilt: a ball met off center leaves to the side by the lean of the barrel: the turn u counts x (1 - tt + tt x T), T = tan(tilt) / its mean; tc: the lean's own push. kept: what the turn (tk) and the place (ck) lose on a ball met squarely, each a tenth of the speed kept.
import sys,os; sys.path[:0]=['../r24-07b2a']; NAME,PARTS=sys.argv[1],sys.argv[2].split(','); FULL=sys.argv[2]; sys.argv=[sys.argv[0]]
import map7,fit7; from map7 import *
m=fit7.m; m=m[m.tl.between(3,70)]; TM=float(np.tan(np.radians(m.tl)).mean())
_d=fit7.data
DR=os.environ.get('BY','ev'); KP=lambda q:q.ev/(1.23*q.bat_speed+.2116*q.release_speed)   # BY: what opens the map: ev (10 mph steps over 90), kept, bat, la, hang (seconds in the air without drag), none of them ev's size but each in standard steps of the balls in the air
_s=dict(ev=lambda q:(q.ev-90)/10,kept=lambda q:(KP(q)-.85)/.11,bat=lambda q:(q.bat_speed-70.5)/5.5,la=lambda q:(q.la-28)/11,hang=lambda q:(q.ev*np.sin(np.radians(q.la.clip(5,80)))-42)/16,off=lambda q:((q.la-q.aa).abs()-18)/10,pitch=lambda q:(q.release_speed-89)/6,**{'h%d'%c:(lambda q,c=c:np.maximum(0,(q.ev-c)/10)) for c in (80,85,90,95)})   # hNN: only mph over NN
DRV=lambda q:np.asarray(_s[DR](q),float)
def data(q): d=_d(q); d['T']=J.array(np.tan(np.radians(q.tl.values))/TM); d['sq']=J.array(((.12-d['kept'])/.1)); d['ev']=J.array(DRV(q).clip(-3,3)); d['of']=J.array(np.asarray(_s['off'](q),float).clip(-3,3)); d['kz']=J.array(np.asarray(_s['kept'](q),float).clip(-3,3)); return d
EV='ev'
E_=dict(**{'j%d'%i:0. for i in range(10)},ma=0.,mb=0.,na=0.,nb=0.,tt=0.,tc=0.,tk=0.,ck=0.,bk=0.,mk=0.,sk=0.,tz=0.); map7.P0.update(E_); fit7.P0.update(E_); map7.PART.update(tilt='tt tc',kept='tk ck mk',keptb='bk sk',mapev=' '.join('j%d'%i for i in range(10)),off2='ma mb',kept2='na nb'); 
def law(x,d):
    u=J.clip(d['u'],-70,70); top=J.clip(-u,0,40)/20; g=(1-x['tt']+x['tt']*d['T'])*(1+x['tk']*d['sq'])
    mu=x['A']-g*(x['kt']*u+(x['ku']-x['kt'])*map7.soft(u,3.))+x['tc']*(d['T']-1)+x['bat']*(1+x['bk']*d['sq'])*d['ad']+x['c']*(1+x['ck']*d['sq'])*d['ins']+x['mk']*d['sq']
    s=J.exp(x['s0']+J.abs(x['kk'])*d['kept']+x['uu']*(u/40)**2/(1+(u/40)**2)+x['sk']*d['sq']); w=jax.nn.sigmoid(x['w']+x['wt']*top+x['wk']*d['kept']); return mu,s,w
_b=map7.back
def back(x,d,p):   # the map in the air bends with exit speed (d['ev']: 10 mph steps over 90): slope between knots x e^(j x ev)
    if not MAPEV: return _b(x,d,p)
    a=jax.nn.sigmoid((d['la']-10)/2); p=J.clip(p-(d['L']-.5)*(x['rl']*(1-a)+x['ra']*a),-60,60); j=J.clip(((p+45)//9).astype(int),0,9); n=J.arange(j.shape[0]); y0,_=knots(x); s0=(y0[1:]-y0[:-1])/9
    sl=J.exp(J.array([x['g%d'%i]+x['h%d'%i] for i in range(10)])[None]+J.array([x['j%d'%i] for i in range(10)])[None]*d['ev'][:,None]+SIDE(x['ma'],x['mb'])*d['of'][:,None]+SIDE(x['na'],x['nb'])*d['kz'][:,None]); y=J.concatenate([J.zeros((sl.shape[0],1)),J.cumsum(sl*9,1)],1); y=y-y[:,5:6]; f=p-J.array(G)[j]
    return (1-a)*(y0[j]+f*s0[j])+a*(y[n,j]+f*sl[n,j]),(1-a)*s0[j]+a*sl[n,j]
# off2, kept2: one number a side, the other way and pulled
SIDE=lambda a,b:J.array([a]*5+[b]*5)[None]
MAPEV=bool({'mapev','off2','kept2'}&set(PARTS)); map7.back=back
map7.law=law; fit7.law=law
D6=[-45,-30,-15,0,15,30,44.999]
def six(X,K,q,d):   # told and seen, six parts of flies 20 to 40 by speed
    mu,s,w=law(X,d); k=front(X,K,d); s2=J.exp(X['s2']); c=np.array([(1-w)*norm.cdf((back(X,d,0*mu+e)[0]-mu)/s)+w*norm.cdf((e-X['m2'])/s2) for e in D6]); P=(c[1:]-c[:-1])*np.asarray(k)[None]; r=[]
    for a,b in ((80,86),(86,92),(92,98),(98,104),(104,125),(98,125)): i=(q.la.between(20,40)&(q.ev>=a)&(q.ev<b)).values; f=q[i&q.fair.values]; r.append((100*P[:,i].sum(1)/P[:,i].sum(),100*np.histogram(f.p,D6)[0]/(f.p.abs()<45).sum(),P[:,i].sum()/len(f)))
    return r
def say(X,K,q,d,n):
    T=lambda v:' '.join('%4.1f'%x for x in v); r=six(X,K,q,d); print('   %s flies past 30 the other way at 80 86 92 98 104 mph: seen %s, told %s | 98 up, six parts: seen %s, told %s | fair told of seen %.3f'%(n,T([x[1][0] for x in r[:5]]),T([x[0][0] for x in r[:5]]),T(r[5][1]),T(r[5][0]),r[5][2]),flush=True)
def bins(X,K,q,d,by,e):  # hard flies, past 30 the other way, seen less told by one input
    mu,s,w=law(X,d); k=np.asarray(front(X,K,d)); s2=J.exp(X['s2']); F=lambda e:np.asarray((1-w)*norm.cdf((back(X,d,0*mu+e)[0]-mu)/s)+w*norm.cdf((e-X['m2'])/s2)); a,b,c=F(-45),F(-30),F(44.999); h=(q.la.between(20,40)&(q.ev>=98)).values; r=[]
    for x,y in zip(e,e[1:]): i=h&(q[by]>=x).values&(q[by]<y).values; f=q[i&q.fair.values]; r.append(100*(f.p<-30).mean()-100*((b-a)*k)[i].sum()/((c-a)*k)[i].sum())
    return ' '.join('%+5.1f'%v for v in r)
if __name__=='__main__':
    tr,te=m[m.y<2026],m[m.y==2026]; D,E=data(tr),data(te); on=sum([map7.PART[p].split() for p in PARTS],[]); s=json.load(open('../r24-07b2d/arms/g.json')); X=dict(map7.P0); X.update(w=-3.)
    if os.path.exists('/root/w/rule-old.json') and NAME!='old': X.update({k:v for k,v in json.load(open('/root/w/rule-old.json'))['X'].items() if k not in E_}); K=J.array(json.load(open('/root/w/rule-old.json'))['K'])
    else: K=None
    X,K,l=fit7.fit(D,on,X,K,it=int(os.environ.get('IT','1500'))); X={k:float(v) for k,v in X.items()}; print(NAME,FULL); read(X,K,te,E,'%s (24-25 %.4f, 26 %.4f)'%(NAME,l,float(nll(X,K,E)))); say(X,K,tr,D,'24-25'); say(X,K,te,E,'26   ')
    for by,e in (('z',[0,1.9,2.2,2.5,2.8,3.1,5]),('tl',[0,26,30,34,38,42,80]),('ins',[-3,-.6,-.3,0,.3,.6,3]),('u',[-20,5,12,18,24,30,60])): print('   seen less told, hard flies, by %s: %s | 26: %s'%(by,bins(X,K,tr,D,by,e),bins(X,K,te,E,by,e)))
    print('  ',{n:round(X[n],3) for n in 'A bat kt ku c s0 kk uu w wt wk m2 s2 rl ra tt tc tk ck mk bk sk ma mb na nb'.split()}); json.dump(dict(X=X,K=np.asarray(K).tolist(),TM=TM),open('/root/w/rule-%s.json'%NAME,'w'))
