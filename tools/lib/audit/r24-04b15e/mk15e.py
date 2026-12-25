# A played arm from a fit: e3 with the miss, the chance in play and the losses changed.   SCR=../fo RULE=.. python3 mk15e.py FIT.json OUT.json [dMID as TYPE=inches ..]
from sim15e import *
p=dict(E0); p.update(json.load(open(sys.argv[1]))); v=prep(C.rows()); a=json.load(open(H+'/../r24-04b15d/arms/e3.json')); h=a['SWING.hit']; add=dict(x.split('=') for x in sys.argv[3:])
[h.pop(k,None) for k in('c0','skew','mu','fu','fo','w','hv')]; h.update(close=True,c1=p['c1'],s=p['sb'],keep=[p['b0'],p['bw'],p['bp4']],over=p['over'],top=p['tl']); mb=MB(v); B=a['SWING.near']['by']
B['aim']={t:round(-(p['md'][i]+float(add.get(t,0)))/p['c1']-mb[i],3) for i,t in enumerate(T)}; B['loss']=dict(zip(T,p['ls'])); a['SWING.bar.loss']=p['bl']; a['SWING.bar.pow']=p['bp']; a['BAT.launchSd']=round(4.5*p['asd']/6.42,3); json.dump(a,open(sys.argv[2],'w'),indent=0); print(h,B['aim'])
