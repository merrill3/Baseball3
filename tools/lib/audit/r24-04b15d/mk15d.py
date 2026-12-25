# A played arm from a fit: d0 with the contact's and the direction's numbers changed.   RULE=.. python3 mk15d.py FIT.json OUT.json [LEVER=json ..]
import sys,os,json
H=os.path.dirname(os.path.abspath(__file__)); a=json.load(open(H+'/../r24-04b15c/arms/d0.json')); p=json.load(open(sys.argv[1])); R=json.load(open(os.environ['RULE'])); T='FF SI FC SL ST CU CH FS'.split(); h=a['SWING.hit']
h.update({k:p[k] for k in('c0','c1','s','mu','fu','w','hv','bow','bowat','over')}); h.update(fo=None,fric=p['fr'],top=p['tl'],skew=p.get('sk',0)); h.pop('mo')
a['BAT.launchSd']=round(4.5*p['asd']/6.42,3); B=a['SWING.near']['by']; B['aim']=dict(zip(T,p['ct'])); B['loss']=dict(zip(T,p['ls'])); a['SWING.bar.loss']=p['bl']; a['SWING.bar.pow']=p['bp']
a['SWING.dir']={'A':R['A'],'turn':-R['gl'],'curve':R['gq'],'bat':R['B0'],'in':R['inn'],'sd':R['s0'],'wide':R['sl'],'soft':R['kk'],'per':p['bper'],'at':p['bat0'],'foot':p['binn'],'mean':.2,'batSd':p['bsd']}
for k in('SWING.pullAt0','SWING.insidePull','SWING.sprayLA','SWING.sprayTop','SWING.sprayCap','SWING.sprayBase','SWING.evPull','SWING.evPullAt','SWING.topLoose'): a.pop(k)
for x in sys.argv[3:]: k,_,v=x.partition('='); a[k]=json.loads(v)
json.dump(a,open(sys.argv[2],'w'),indent=0)
