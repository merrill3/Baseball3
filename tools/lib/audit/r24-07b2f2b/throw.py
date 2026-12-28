# 7b2f2b, 544b part 5: the long throw. Relays by the length of the throw, from the plays' own words; what a better arm is worth by length; tag-ups as a clock (the runner leaves at the catch, so his speed prices the throw's feet); a ball's flight by physics, with one bounce.   python3 -W ignore throw.py
from years_lib import *; import math
B=pd.read_pickle('/root/w6/b.pkl'); H=pd.read_pickle('/root/w6/plays.pkl')
# relays: every out at a base on an outfielder's throw; the men named between him and the last
P=r'out at (2nd|3rd|home)(?: on the throw)?, ((?:left|center|right) fielder [^.]*)\.'; x=B.assign(des=B.des.str.replace(r'\b(Jr|Sr|St|[A-Z])\.',r'\1',regex=True)); m=x.des.str.extract(P); x=x[m[0].notna()].assign(base=m[0],way=m[1]); x['hands']=x.way.str.count(r' to (?:pitcher|catcher|first|second|third|shortstop)'); x=x[x.hands>0]
z=B[B.caught&B.des.str.contains(r'(?:flies|lines|sacrifice|grounded|pops).*double play')&B.des.str.contains('out at home')].copy(); z['way']=z.des.str.replace(r'\b(Jr|Sr|St|[A-Z])\.',r'\1',regex=True).str.extract(r'double play, ((?:left|center|right) fielder [^.]*)\.')[0]; z=z[z.way.notna()].assign(base='home'); z['hands']=z.way.str.count(r' to (?:pitcher|catcher|first|second|third|shortstop)'); x=pd.concat([x,z[(z.hands>0)&~z.ab.isin(x.ab)]])
pl=H.drop_duplicates('ab').set_index('ab')[['x','yy']]; x=x.join(pl,on='ab',rsuffix='_p'); bs={'2nd':(0,127.28),'3rd':(-63.64,63.64),'home':(0,0)}; _a=np.radians(x.p); x['x']=x.x.fillna((x.far*np.sin(_a)).where(x.caught)); x['yy']=x.yy.fillna((x.far*np.cos(_a)).where(x.caught)); x['L']=[math.hypot(bs[b][0]-u,bs[b][1]-v) for b,u,v in zip(x.base,x.x,x.yy)]; x=x[x.L.notna()]
W=[0,140,170,200,230,260,290,320,360,460]; lab=['%d-%d'%(W[i],W[i+1]) for i in range(len(W)-1)]; print('1. outs on an outfielder\'s throw, 2021 to 2026: %d. Share of 100 that went through another man (outs), by feet from the pick-up to the base\n   %-26s'%(len(x),'')+' '.join('%-10s'%l for l in lab))
f=lambda d:' '.join('%-10s'%('%3.0f (%d)'%(100*(g.hands>1).mean(),len(g)) if len(g)>=10 else '  . (%d)'%len(g)) for g in (d[(d.L>=W[i])&(d.L<W[i+1])] for i in range(len(W)-1)))
for n,d in [(b,x[x.base==b]) for b in bs]+[('home, on a caught fly',x[(x.base=='home')&x.caught]),('home, on a hit',x[(x.base=='home')&~x.caught]),('all, 2021 to 2023',x[x.y<2024]),('all, 2024 to 2026',x[x.y>2023])]: print('   %-26s'%n+f(d))
print('   through a man, by his place (all bases):',x[x.hands>1].way.str.extract(r' to (pitcher|catcher|first|second|third|shortstop)')[0].value_counts().to_dict())
# a better arm by length
print('\n2. what 5 mph more arm takes off the runner\'s chance (logit), by length of throw: what happened, with Savant\'s estimate for an average fielder (pf) held | what Savant itself gives an arm (its estimate with this fielder less with an average one) | plays'); J['alg']=lgt(J.pf.clip(.003,.997)); J['alg2']=J.alg**2; J['aa']=(J.arm-88)/5
D=J[J.aa.notna()&J.pf.between(.08,.92)&(J.pr.between(.01,.99))]
for k in ('b2','s13','s2h','d1h','b3','f3h'):
    d=D[D.kind==k]; o=[]
    for i in range(1,len(W)-1):
        q=d[(d.L>=W[i])&(d.L<W[i+1])]
        if len(q)>=250: r=say(q,['alg','alg2']+(['two'] if q.two.std()>0 else [])+['aa'],['aa'])[3:]; s=np.polyfit(q.aa,lgt(q.pr.clip(.01,.99))-lgt(q.pf),1)[0]; o.append('%s: %s | %+.2f | %d'%(lab[i],r,s,len(q)))
    print('   %-4s'%k,'   '.join(o))
# tag-ups
F=H[(H.kind=='f3h')&H.L.notna()&H.vr.notna()&H.w.notna()].copy(); F['one']=1.; F['aa']=(F.arm.fillna(88)-88)/5; F['s']=F.vr-27.5; F['two']=F.two; print('\n3. tag-ups from third, %d: tried, and safe when tried, by feet from the catch to home (as written; Statcast\'s own carry less ours: %s ft at 10 50 90%%)'%(len(F),' '.join('%.0f'%v for v in (F.hit_distance_sc-F.L).quantile([.1,.5,.9]))))
V=[0,170,190,210,230,250,270,290,310,330,450]; g=[F[(F.L>=V[i])&(F.L<V[i+1])] for i in range(len(V)-1)]; print('   feet      '+' '.join('%8s'%('%d-%d'%(V[i],V[i+1])) for i in range(len(V)-1))); print('   plays     '+' '.join('%8d'%len(q) for q in g)); av=lambda q,c:100*np.average(q[c],weights=q.w); print('   tried     '+' '.join('%8.0f'%av(q,'tr') for q in g)); print('   Savant    '+' '.join('%8.0f'%av(q,'pp') for q in g)); print('   safe      '+' '.join('%8.0f'%av(q[q.tr==1],'made') if (q.tr==1).sum()>20 else '       .' for q in g))
def ln(d,cols,y):  # least squares, for Savant's own logit
    X=np.c_[np.ones(len(d)),d[cols].values.astype(float)]; b=np.linalg.lstsq(X,d[y].values,rcond=None)[0]; r=d[y].values-X@b; V=np.linalg.inv(X.T@X); V=V@(X.T@(X*(r**2)[:,None]))@V; return dict(zip(cols,b[1:])),dict(zip(cols,np.sqrt(np.diag(V))[1:]))
dv=(.094,.128); print('   a runner\'s ft/s is worth %.3f (ours, by acceleration alone) to %.3f s (Savant\'s home to first) over 90 ft; so the throw\'s pace, seconds for 50 ft more:'%dv)
F['ll']=lgt(F.pf.clip(.003,.997)); F['l5']=(F.L-240)/50
for a,b in ((170,230),(200,260),(230,290),(260,330),(170,330)):
    q=F[F.L.between(a,b)]; B1,E1,_=fit(q,['l5','s','two','aa']); q2=q[q.pf.between(.03,.97)]; B2,E2=ln(q2,['l5','s','two'],'ll'); T=lambda z:.05+z/(87*1.46667*(.9-.22*min(1,max(0,(z-100)/200)))); print('   %d to %d ft: MLB tried: length %+.2f (%.2f), speed %+.2f (%.2f), so %.2f to %.2f s | Savant: %.2f to %.2f s | ours, 87 mph: %.2f s | plays %d'%(a,b,B1['l5'],E1['l5'],B1['s'],E1['s'],*[-B1['l5']*-0+abs(B1['l5']/B1['s'])*v for v in dv],*[abs(B2['l5']/B2['s'])*v for v in dv],(T(b)-T(a))/(b-a)*50,len(q)))
q=F[F.L.between(170,330)]; print('   arm there: 5 mph %s'%say(q,['l5','s','two','aa'],['aa']),'(what 5 mph is worth on our clock at 240 ft: %.2f s; in speed terms %.2f to %.2f of logit)'%((lambda t:(t(87)-t(92),*[(t(87)-t(92))/v*fit(q,['l5','s','two','aa'])[0]['s'] for v in dv]))(lambda a:240/(a*1.46667*(.9-.22*.7)))))
# physics
K=.5*.0740*.0458/.3203; CD,CL=.33,.15
def go(mph,a,d,hop=True):   # seconds to d ft, height there; one bounce keeps .6 of the way along and .5 of the drop (a guess for grass)
    x,y,t=0.,6.,0.; vx,vy=mph*1.46667*math.cos(a),mph*1.46667*math.sin(a); n=0; h=.004
    while x<d and t<9:
        v=math.hypot(vx,vy); ax=-K*v*(CD*vx+CL*vy*(n==0)); ay=-32.17-K*v*(CD*vy-CL*vx*(n==0)); vx+=ax*h; vy+=ay*h; x+=vx*h; y+=vy*h; t+=h
        if y<=.12 and vy<0:
            n+=1
            if n>1 or not hop: return 99,0,n
            vy=-.5*vy; vx*=.6+.15*(abs(vy)/max(1,vx)<.25)
    return (t,y,n) if x>=d else (99,0,n)
print('\n4. a thrown ball by physics (drag .33, backspin lift .15; after one bounce .75 of its pace on a flat hop, .6 on a steep one: guesses), quickest way there, caught under 7 ft: on the fly (degrees up) | with one bounce | ours at that arm\n   feet  '+''.join('%-34s'%('%d mph'%m) for m in (80,87,94)))
for d in (150,200,250,275,300,325,350):
    o=[]
    for mph in (80,87,94):
        z=[(go(mph,a/57.3,d,False),a) for a in np.arange(-2,42,1.)]; z=[(r[0],a) for r,a in z if r[0]<90 and r[1]<7]; fl=min(z) if z else None; z=[(go(mph,a/57.3,d),a) for a in np.arange(-2,30,1.)]; z=[(r[0],a) for r,a in z if r[0]<90 and r[2]==1 and r[1]<7]; hp=min(z) if z else None; u=min(1,max(0,(d-100)/200)); o.append('%-34s'%('%s | %s | %.2f'%('%.2f (%2.0f)'%fl if fl else 'none     ','%.2f (%2.0f)'%hp if hp else 'none     ',.05+d/(mph*1.46667*(.9-.22*u)))))
    print('   %-5d '%d+''.join(o))
