# An arm from g7 and a fit of sim15c.py.   python3 mk15c.py FIT.json OUT.json [key=value ..]   keys of SWING.hit, or any lever's path; aim.TYPE=v
import json,sys,os; H=os.path.dirname(os.path.abspath(__file__)); f=json.load(open(sys.argv[1])); g=json.load(open(H+'/../r24-04b18b/arms/g7.json')); T='FF SI FC SL ST CU CH FS'.split()
g['SWING.sprayTop']=f['st']; h={k:f[k] for k in('c0','c1','s','mu','mo','fu','fo','w','hv')}; h.update(R=2.7,grip=round(2/7,4),q=.2242,qs=.00091,spin=1.25,at=9.03,per=.806,up=1.58,own=.127,back=f['d0'],deep=f['dz'],off=f['lk'],top=f['tl'],sx=f['sx'])
B=g['SWING.near']['by']; [B.pop(k) for k in('lift','loss','core')]; B['loss']=dict(zip(T,f['ls'])); B['aim']={t:-0+v for t,v in zip(T,f['ct'])}; B['slope']['CU']=round(B['slope']['CU']-.68,4)
g['SWING.bar.loss']=f['bl']; g['SWING.bar.pow']=f['bp']; g['BAT.launchSd']=4.5
for k in('SWING.heightLA','SWING.attack','SWING.depthLA','SWING.offCore','SWING.rollOver','SWING.offUnder','SWING.launchCurve','SWING.launchCurveUnder','SWING.offLoss','SWING.offPow','SWING.launchPow','SWING.fairShare','SWING.pathFade')+tuple('TYPE.%s.lift'%t for t in T): g.pop(k,None)
for a in sys.argv[3:]:
    k,v=a.split('='); v=json.loads(v)
    if k.startswith('aim.'): B['aim'][k[4:]]=v
    elif k in h: h[k]=v
    else: g[k]=v
g['SWING.hit']=h; json.dump(g,open(sys.argv[2],'w'),indent=0)
n=lambda o:sum(n(v) for v in(o.values() if isinstance(o,dict) else o)) if isinstance(o,(dict,list)) else int(o is not None and not isinstance(o,bool)); print('numbers in the arm',n(g),'g7',n(json.load(open(H+'/../r24-04b18b/arms/g7.json'))),'| near.by',n(B))
