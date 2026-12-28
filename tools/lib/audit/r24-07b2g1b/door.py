# 7b2g1b part 2.8: Door B on paper: one timing error, set against the pitcher's fastballs, in place of the cube; misses, fouls and place read together on MLB's own swings (bench.js).   python3 -W ignore door.py NAME [free groups: reach keep]
from benchlib import *; A=json.load(open(H+'/../r24-07b2g1/arms/a.json'))['SWING.bat']; Z={t:0 for t in 'FF SI FC SL ST CU CH FS'.split()}; G5=[0,3,6,11,17]
PER,FOOT0=None,None
P0=dict(m0=0,m3=-6,m6=-14,m11=-20,m17=-28, s0=14,s6=19,s17=18, late=1.,count=1.,ins=3.4,lowF=3.4,lowS=6.5, a0=-28,a6=-15,a17=-14, e0=4,e6=15,e17=5, lc=.9)
ST=dict(m0=1,m3=1,m6=1,m11=1,m17=1,s0=.8,s6=.8,s17=.8,late=.3,count=.4,ins=.5,lowF=.5,lowS=.5,a0=1.5,a6=1.5,a17=1.5,e0=.8,e6=.8,e17=.8,lc=.3,kc=.05,top=.004,rise=.08,toward=.08,aper=.08,same=.5,rr=.4,dm=.4,dsd=.4,cat=.4,velo=.25,upN=.08,upS=.08,towN=.05,towS=.05,sideN=.25,sideS=.25,ch=.4,cn=.05,ll=.4,llN=.4,sb=.03,ss=.04,sA=.4,spot=.4,kw=.1,**{'r'+t:.02 for t in Z})
MEAS=json.load(open(os.environ['MEAS'])) if 'MEAS' in os.environ else {}   # 7b2g1d: measured inside MLB's cells (r24-07b2g1d/slope.py), never fitted
EQ=[.1,.25,.5,.75]+([.9,.97] if 'EW' in os.environ else []); EW=float(os.environ.get('EW','.6')); FT=float(os.environ.get('FT','.35'))
def setup(p,extra=None):
    q={**p,**MEAS}; lev={'SWING.along.reach.pow':0,'SWING.along.reach.inside':q['ins'],'SWING.along.reach.low':1,'SWING.hit.deep':{t:q['lowF'] if t in('FF','SI') else q['lowS'] for t in Z}}
    if 'top' in q: lev['SWING.hit.top']=TOP*q['top']   # 7b2g1d
    if 'velo' in q: lev['SWING.veloSd']=q['velo']
    lev['SWING.along.per']=AP*q.get('aper',1); lev['SWING.along.foot']=AF+AP*q.get('aper',1)*(q['ins']-1.9935); lev['SWING.along.at']=AA+q.get('spot',0)
    lev['SWING.bat']={'ms':1,'pow':0,'same':Z,'other':Z,'left':Z,'lean':q.get('lean',0),**BAT,'per':q.get('per',BAT['per']),'fast':q.get('fast',BAT['fast']),'foot':q.get('foot',BAT['foot']),'up':q.get('up',BAT['up']),**({'rise':{'x':q['rx'],'y':q['ry'],'climb':q.get('rc',0)}} if 'rx' in q else {}),'mean':q.get('dm',BAT['mean']),'sd':q.get('dsd',BAT['sd']),'climb':{**BAT['climb'],'at':q.get('cat',BAT['climb']['at']),'noise':max(0,q.get('cn',BAT['climb']['noise'])),**{k:q[j] for k,j in (('per','cper'),('foot','cfoot'),('up','cup')) if j in q}}}
    if 'sb' in q: lev['SWING.steer.bat']=SR['bat']*q['sb']; lev['SWING.steer.sd']=SR['sd']+q['ss']; lev['SWING.steer.A']=SR['A']+q['sA']   # 7b2g1c: the ball off the real bat, not the camera's
    if 'rFF' in q:
        for t in Z: lev['TYPE.%s.reach'%t]=TR[t]*q['r'+t]
    if 'kc' in q: lev['SWING.hit.keep']=[K0[0],K0[1]*q['kc'],K0[2],K0[3]*q['kc'],K0[4]]
    lev.update(extra or {})
    g=[0,6,17]; f=lambda a,x:float(np.interp(x,g,[a+0 for a in a]))
    k=lambda n:[f([q[n+'0'],q.get(n+'6',q[n+'0']+(q.get(n+'17',q[n+'0'])-q[n+'0'])*6/17),q.get(n+'17',q[n+'0'])],x) for x in G5]
    X=[-4]+G5; mid=[q['m%d'%x] for x in G5]; mid=[mid[0]+(mid[0]-mid[1])*4/3]+mid; w=lambda n:[k(n)[0]]+k(n)
    t={'g':X,'mid':mid,'sd':w('s'),'late':q['late'],'count':q['count'],**({'count0':q['count0']} if 'count0' in q else {})}
    if 'a0' in q: t.update({'at':w('a'),'early':w('e'),'lateCost':[q['lc']]*6})
    t.update({x:q[x] for x in ('rise','toward','same','rr') if x in q})
    if 'more' in q: t['more']=q['more']
    if 'upN' in q: t.update(up=[q['upN'],q.get('upS',q['upN'])],tow=[q['towN'],q.get('towS',q['towN'])],side=[q['sideN'],q.get('sideS',q['sideN'])],ch=q['ch'],ll=q.get('ll',0),llN=q.get('llN',0),fam=q.get('fam',0),sweep=q.get('sweep',0),hand=q.get('hand',0),ownp=q.get('ownp',0),os=q.get('os',0),ang=q.get('ang',0),angs=q.get('angs',0))   # 7b2g1c
    return {'levers':lev,'time':t,'stand':q.get('stand',0),'camera':[q.get('camD',0),q.get('camC',0)],'tie':q.get('tie',0),'turnside':q.get('turnside',0),'turnup':q.get('turnup',0)}
SR=R2['SWING.steer']; K0=R2['SWING.hit.keep']; AL,TR=json.loads(subprocess.run(['node','-e',"const B=require('./tools/lib/load.js').loadCore();const o={};for(const t in B.tune.TYPE)o[t]=B.tune.TYPE[t].reach;console.log(JSON.stringify([Object.assign({velo:B.tune.SWING.veloSd,hittop:B.tune.SWING.hit.top},B.tune.SWING.along),o]))"],cwd=H+'/../../../..',capture_output=True,text=True).stdout)
VS=AL['velo']; AL.pop('hittop'); TOP=R2['SWING.hit.top']; AF,AP,AA=AL['foot'],AL['per'],AL['at']; EV0=None
BAT=dict(per=1.49,fast=.85,foot=2.97,up=-.51,mean=-.9,sd=5.5,climb=dict(at=9.3,per=.87,up=2.72,foot=-1.72,noise=.68))   # the bat's angles by the place, MLB's slopes inside one hitter (inside.py): no kinds
HOLD=set(); P1={}; E6=np.arange(9,58,6);
def resid(M,e,i,parts=False):
    s=score(M,e); ty=np.array(M.pitch_type.map(TM)); r=[(np.array([100*((e.c.values[ty==t]==0).mean()-(M.c.values[ty==t]==0).mean()) for t in range(8)]),np.array([.35,.35,.35,.35,.45,.45,.4,.7])),([s['missall']],.2),([s['foul']-s['foulM']+(FT if HOLD else 0)],.12 if HOLD else .35),(s['place'][0,1:].ravel(),1.),(s['place'][1,1:].ravel(),2.)]
    c=[]
    for gs in ([0,1,2],[3,4],[5,6],[7,8]):
        x=e[i&e.g.isin(gs)]; y=M[i&M.g.isin(gs)]
        for a in E6:
            u,v=(x.front>=a)&(x.front<a+6),(y.front>=a)&(y.front<a+6); c.append(100*((x.c[u]==0).mean()-(y.c[v]==0).mean()) if min(u.sum(),v.sum())>=150 else 0.)
    r.append((np.array(c),4.))
    for cc in ((0,2),(2,0)):     # the count: ahead and behind, middle on fastballs
        b,k=cc; w=lambda D:D[i&(D.g==1)&(D.c>0)&((D.strikes==2) if k==2 else (D.balls>D.strikes)&(D.strikes<2))].front.median(); r.append(([w(e)-w(M)],.4))
    for lo,hi in ((85,91),(91,94),(94,97),(97,110)): w=lambda D:D[i&(D.g==1)&(D.c>0)&D.v.between(lo,hi)].front.median(); r.append(([w(e)-w(M)],.7))
    vb=[80,91,93,95,97,105]      # misses by the speed of his fastballs
    for gs in ([0,1,2],[3,4,5,6,7,8]): w=lambda D:np.array([100*(D[D.g.isin(gs)&(D.v+D.gap).between(u,x)].c==0).mean() for u,x in zip(vb,vb[1:])]); r.append((w(e)-w(M),1.))
    for ks in ([0,1,2],[3,4,5]):      # the place by height, touched
        for u,w0 in ((0,1.6),(1.6,2.4),(2.4,3.2),(3.2,5)): w=lambda D:D[i&(D.c>0)&D.k.isin(ks)&D.z.between(u,w0)].front.median(); r.append(([w(e)-w(M)],.7))
    if EV0 is not None:
        for gs in ([0,1,2],[3,4,5],[6,7,8]): r.append((np.quantile(e[(e.c==2)&e.g.isin(gs)].ev,EQ)-M[(M.c==2)&M.g.isin(gs)].launch_speed.quantile(EQ).values,EW if HOLD else 1.))
    r.append(([a.front.median()-b.front.median() for a,b in ((e[i&(e.c>0)&(e.k==k)],M[i&(M.c>0)&(M.k==k)]) for k in range(6))],.5))
    if 'dm' in P1:
        for R in (True,False):
            for k in range(6): x,y=e[i&(e.c>0)&(e.k==k)&(e.R==R)].ad,M[i&(M.c>0)&(M.k==k)&(M.R==R)&M.ad.notna()].ad; r.append((x.quantile([.1,.5,.9]).values-y.quantile([.1,.5,.9]).values,np.array([.9,.5,.9]) if HOLD else np.array([1.4,.6,1.4])))
        for k in range(6): r.append(([e[i&(e.c==2)&(e.k==k)].aa.median()-M[i&(M.c==2)&(M.k==k)].aa.median()],.6))
    if 'sb' in P1:   # where fair balls land
        x,y=e[(e.c==2)&(e.land.abs()<=45)],M[(M.c==2)&M.p.notna()&M.launch_angle.notna()&(M.p.abs()<=45)]; D6=np.arange(-45,46,15); h=lambda v:100*np.histogram(v,D6)[0]/max(len(v),1)
        for R in (True,False): r.append((h(x[(x.la<10)&(x.R==R)].land)-h(y[(y.launch_angle<10)&(y.R==R)].p),2.))
        r.append((h(x[x.la.between(10,25)].land)-h(y[y.launch_angle.between(10,25)].p),1.5)); r.append((h(x[x.la>25].land)-h(y[y.launch_angle>25].p),1.5)); r.append(([100*((x[(x.ev>=95)&(x.la>25)].land<-30).mean()-(y[(y.launch_speed>=95)&(y.launch_angle>25)].p<-30).mean())],1.5))
        r.append(([slope(x.front,x.land,x)-slope(y.front,y.p,y)],.12))
    if HOLD:   # 7b2g1c: the climb's middle by launch
        x,y=e[i&(e.c==2)&e.aa.notna()],M[i&(M.c==2)&M.aa.notna()&M.launch_angle.notna()]; r.append(([x[x.la.between(u,w)].aa.median()-y[y.launch_angle.between(u,w)].aa.median() for u,w in LB3],.4)); r.append(([np.subtract(*x[x.la.between(u,w)].aa.quantile([.9,.1]))-np.subtract(*y[y.launch_angle.between(u,w)].aa.quantile([.9,.1])) for u,w in LB3],.9))
    if 'PAIR' in os.environ:   # 7b2g1e: the place (never the direction) by kind and hand pair, 25 50 75
        pr=((~M.R)*2+(~M.same.astype(bool))*1).values
        for k in range(6):
            for z in range(4):
                u,v=i&(e.c>0).values&(M.k==k).values&(pr==z),i&(M.c>0).values&(M.k==k).values&(pr==z)
                if v.sum()>=250: r.append((np.quantile(e.front[u],[.25,.5,.75])-np.quantile(M.front[v],[.25,.5,.75]),.6*max(1,(1500/v.sum())**.5)))
    for a in ('ins',):
        for gs in ([0,1,2],[3,4,5],[6,7,8]):
            w=lambda D:np.polyfit(*[D[i&D.g.isin(gs)&D[a].between(*((-1.,1.) if a=='ins' else (1.4,3.4)))][x] for x in (a,'front')],1)[0]; r.append(([w(e)-w(M)],.6))
    return r if parts else np.concatenate([np.asarray(a)/b for a,b in r])
def slope(f,p,D): la=D.la if 'la' in D else D.launch_angle; ev=D.ev if 'ev' in D else D.launch_speed; w=la.between(-5,25)&(ev>=88)&f.notna(); return np.polyfit(f[w],p[w],1)[0]   # degrees the ball turns an inch of place
def wrong(x,y,b): a,c=[np.histogram(np.clip(v,b[0],b[-1]-1e-6),b)[0]/len(v) for v in (x,y)]; return 50*np.abs(a-c).sum()
LB3=[(8,12),(12,16),(16,20),(20,24),(24,28),(28,32),(32,38)]
EB,LB=np.arange(30,121,5),np.arange(-90,91,10)
def go(p,d,name,n=6,extra=None):
    i=(d.bat_speed>=50).values; ks=[k for k in p if k not in HOLD]; f=lambda q,nm='f':resid(d,told(d,run(setup(q,extra),nm)),i); r=f(p); lam=.03; print(name,'start',round((r**2).sum(),1),flush=True)
    for it in range(n):
        Jm=np.stack([(f({**p,k:p[k]+ST.get(k,.02)})-r)/ST.get(k,.02) for k in ks],1); S=np.array([ST.get(k,.02) for k in ks]); Js=Jm*S; ok=False
        for _ in range(4):
            st=np.linalg.solve(Js.T@Js+lam*np.diag(np.diag(Js.T@Js)+1e-6),-Js.T@r)*S; q={**p,**{k:p[k]+np.clip(a,-6*s,6*s) for k,a,s in zip(ks,st,S)}}
            for k in ('e0','e6','e17','lc'): q[k]=max(q[k],0) if k in q else None
            q={k:v for k,v in q.items() if v is not None}; r1=f(q)
            if (r1**2).sum()<(r**2).sum(): ok=True; break
            lam*=5
        if not ok: break
        g=(r**2).sum()-(r1**2).sum(); p,r=q,r1; lam=max(lam/4,1e-3); print(name,it,round((r**2).sum(),1),flush=True)
        if g<2: break
    return p,r
if __name__=='__main__':
    nm=sys.argv[1]; d=swings(int(os.environ.get('N','100000')),seed=5); write(d); p=dict(P0); 
    if len(sys.argv)>2 and sys.argv[2]!='-' and os.path.exists('out/door-%s.json'%sys.argv[2]): p.update(json.load(open('out/door-%s.json'%sys.argv[2])))
    p.setdefault('rise',.45); p.setdefault('spot',0.); p.setdefault('aper',.8); p.setdefault('toward',.15); p.setdefault('velo',VS); EV0=np.quantile((lambda e:e[e.c==2].ev)(told(d,run({},'t'))),[.1,.25,.5])
    if 'reach' in sys.argv: p.update({k:v for k,v in {'r'+t:1. for t in Z}.items() if k not in p})
    if 'll' in sys.argv: p.setdefault('ll',.5); p.setdefault('llN',.1)   # 7b2g1e, a diagnosis only: left against left, no cause
    if 'top' in sys.argv: p.setdefault('top',1.)
    if 'keep' in sys.argv: p.setdefault('kc',1.)
    if 'flat' in sys.argv: p.pop('s6',None); p.pop('s17',None)
    if 'onea' in sys.argv: p.pop('a6',None); p.pop('a17',None)
    if 'oldmiss' in sys.argv: [p.pop(k,None) for k in ('a0','a6','a17','e0','e6','e17','lc')]
    [p.pop(k,None) for k in ('a6','a17','s6') if 'twos' in sys.argv]
    if 'bat' in sys.argv: p.pop('same',None); p.setdefault('rr',1.2); p.setdefault('dm',BAT['mean']); p.setdefault('dsd',BAT['sd']); p.setdefault('cat',9.3); P1.update(dm=1)
    if 'c' in sys.argv:   # 7b2g1c: rise, break and release side in place of rise, toward and rr; his own direction (lean) and where he stands (stand) are set from own.py, not fitted
        [p.pop(k,None) for k in ('rise','toward','rr','same')]; [p.setdefault(k,v) for k,v in dict(upN=-.5,upS=-.5,towN=.55,towS=.55,sideN=-1.6,sideS=-1.6,ch=-2.4,cn=.62,lean=1.2,stand=3.1,camD=3.8,camC=0.).items()]; HOLD.update(('lean','stand','camD','camC','dsd')); p['dsd']=3.1
        if 'steer' in sys.argv: [p.setdefault(k,v) for k,v in dict(sb=1.12,ss=-.1,sA=0.).items()]; P1.update(sb=1)
        if 'one' in sys.argv: [p.pop(k,None) for k in ('upS','towS','sideS')]
        if 'twos' in sys.argv: p.pop('s6',None)
        if 'widen' in sys.argv: p.setdefault('s17',p['s0'])
    HOLD.update(k for k in os.environ.get('HELD','').split() if k in p)   # 7b2g1h: numbers held at the start's
    H0={k:p[k] for k in HOLD}
    p,r=go(p,d,nm); assert all(p[k]==v for k,v in H0.items()); print('sum of squares',round((r**2).sum(),1),'numbers',len(p)); json.dump({k:round(float(v),4) for k,v in p.items()},open('out/door-%s.json'%nm,'w'),indent=0); print({k:round(float(v),2) for k,v in p.items()}); score(d,told(d,run(setup(p),nm)),nm)
