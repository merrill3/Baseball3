# 7b2f9 (651), part 5: low balls on no infielder's list, by who had them, result, bunt, launch, filled in, direction; and the like in our seasons.   python3 -I -W ignore none5.py
import pandas as pd,numpy as np
b=pd.read_pickle('/root/w/bb.pkl'); b=b[b.launch_speed.notna()&b.launch_angle.notna()].copy()
# filled in: a speed and angle that comes far more often than its neighbours (same angle, within .5 mph)
b['s10']=(b.launch_speed*10).round().astype(int); c=b.groupby(['s10','launch_angle']).size(); D={k:v for k,v in c.items()}; nb=lambda k:np.mean([D.get((k[0]+d,k[1]),0) for d in (-5,-4,-3,-2,2,3,4,5)]); F={k for k,v in D.items() if v>=15 and v>4*(nb(k)+.5)}; b['fill']=[k in F for k in zip(b.s10,b.launch_angle)]; print('filled in: %d pairs of speed and angle, %d balls, of all in play %.2f %%; the commonest: %s'%(len(F),b.fill.sum(),100*b.fill.mean(),[(k[0]/10,k[1],D[k]) for k in sorted(F,key=lambda k:-D[k])[:6]]))
l=b[b.launch_angle<10].copy(); l['by']=np.select([l.pos_==1,l.pos_==2,l.pos_.between(3,6),l.pos_>=7],['P','C','inf','of'],'?'); l['res']=np.select([(l.hit==1),l.err==1],['hit','err'],'out')
# the state of each ball: 1 on an infielder's list, 2 an outfielder's, 0 none, -1 can't be told (its key is shared) -> dealt by the like
l['st']=np.select([l.lpos.between(3,6),l.lpos>=7,~l.cand],[1,2,0],-1); print('low balls',len(l),l.groupby('y').size().to_dict(),'| can\'t be told %.1f of 100'%(100*(l.st<0).mean()))
g=['by','res','bunt','fill']; k=l[l.st>=0].groupby(g).st.value_counts(normalize=True).unstack(fill_value=0).reindex(columns=[0,1,2],fill_value=0); w=l[g].merge(k.reset_index(),on=g,how='left')[[0,1,2]].values
for s in (0,1,2): l['w%d'%s]=np.where(l.st==s,1.,np.where(l.st<0,np.nan_to_num(w[:,s]),0.))
Y=(2024,2025,2026); P=lambda k,c='w0':' '.join('%6.1f'%(1000*(l[c]*k)[l.y==y].sum()/(l.y==y).sum()) for y in Y)+'  all %6.1f'%(1000*(l[c]*k).sum()/len(l))
print('of 1,000 low balls (2024 2025 2026): on an infielder\'s list',P(l.y>0,'w1'),'| an outfielder\'s',P(l.y>0,'w2'),'| nobody\'s',P(l.y>0))
nb_=~l.bunt
print('NOBODY\'S LIST, of 1,000 low balls'); print('  bunts',P(l.bunt)); 
for y,t in (('P','pitcher'),('C','catcher'),('inf','infielder'),('of','through, outfielder')):
    for s in ('out','err','hit'): print('  %-22s %-4s %s | launch 5 to 10: %s | filled in %s'%(t,s,P(nb_&(l.by==y)&(l.res==s)),P(nb_&(l.by==y)&(l.res==s)&(l.launch_angle>=5)),P(nb_&(l.by==y)&(l.res==s)&l.fill)))
print('OUTFIELDER\'S LIST, low'); [print('  %-4s %s | launch 5 to 10 %s'%(s,P(l.res==s,'w2'),P((l.res==s)&(l.launch_angle>=5),'w2'))) for s in ('out','err','hit')]
t=nb_&(l.by=='of')&(l.hit==1); print('balls through %s of 1,000: by list, of 100 through: infielder\'s %.1f, outfielder\'s %.1f, nobody\'s %.1f'%(P(t,'w1').split('all')[1],*[100*(l[c]*t).sum()/t.sum() for c in ('w1','w2','w0')]))
print('  nobody\'s through, by launch: under -10, -10 0 5 to 10:',' '.join('%.1f'%(1000*(l.w0*(t&(l.launch_angle>=a)&(l.launch_angle<z))).sum()/len(l)) for a,z in ((-90,-10),(-10,0),(0,5),(5,10))),'| deflected, of 100:','%.0f'%(100*(l.w0*(t&l.defl)).sum()/(l.w0*t).sum()),'| by speed 0 70 80 90 98:',' '.join('%.1f'%(1000*(l.w0*(t&(l.mph>=a)&(l.mph<z))).sum()/len(l)) for a,z in ((0,70),(70,80),(80,90),(90,98),(98,130))))
d=np.arange(-45,46,10); print('  nobody\'s through, of 100 through in that direction (as written, by tens from -45):',' '.join('%.0f'%(100*(l.w0*(t&(l.wp>=a)&(l.wp<a+10))).sum()/max(1,(t&(l.wp>=a)&(l.wp<a+10)).sum())) for a in d[:-1])); 
v=(l.w0*t)*1.; k=v>0.99; print('  infielders\' plays nobody lists, why: launch 10 50 90:',np.percentile(l.launch_angle[(l.w0>.99)&nb_&(l.by=='inf')],[10,50,90]),'speed',np.percentile(l.mph[(l.w0>.99)&nb_&(l.by=='inf')],[10,50,90]),'events',l.events[(l.w0>.99)&nb_&(l.by=='inf')].value_counts(normalize=True).head(6).round(2).to_dict())
l.drop(columns=['s10']).to_pickle('/root/w/l5.pkl')
# ours: the like, launch under 9.5 (Savant writes whole degrees), Montreal and the high parks out for ours, Denver out for MLB
import os
R=[]
for s in (631,632,633,634):
    a=np.fromfile('/root/w/s651/hbfw-%d.f32'%s,'f4').reshape(-1,102)[:,:24]; o=pd.DataFrame(a,columns='ev la L code who park bases outs caught sp t x y x3 y3 x4 y4 x5 y5 x6 y6 xp yp bunt'.split()); o=o[(o.la<9.5)&(o.park!=-1)&(o.park!=-3)&(o.bunt==0)]; o['s']=s; R.append(o)
o=pd.concat(R); m=l[nb_&(l.home_team!='COL')]; sp=[0,60,70,80,90,98,140]; la=[-91,-30,-10,0,5,10]
o['hit']=o.code>=8; o['err']=o.code==7; O=lambda k:' '.join('%.1f'%(1000*k[o.s==s].mean()) for s in (631,632,633,634))
print('\nOURS AND MLB, of 1,000 low balls, no bunts; and ours put to MLB\'s speed, launch and side'); C=lambda z,e,a,L:pd.cut(z[e],sp,labels=False)*100+pd.cut(z[a],la,labels=False,right=False)*10+L
mc=C(m,'launch_speed','launch_angle',(m.stand=='L')*1); oc=C(o,'ev','la',o.L); r=(mc.value_counts(normalize=True)/oc.value_counts(normalize=True)); W=oc.map(r).fillna(0).values; W=W/W.mean()
for n,k,q in (('pitcher out',(m.pos_==1)&(m.hit==0)&(m.err==0),(o.who==0)&~o.hit&~o.err),('pitcher hit, error',(m.pos_==1)&((m.hit==1)|(m.err==1)),(o.who==0)&(o.hit|o.err)),('catcher all',(m.pos_==2),(o.who==1)),('first all',(m.pos_==3),(o.who==2)),('second all',m.pos_==4,o.who==3),('third all',m.pos_==5,o.who==4),('short all',m.pos_==6,o.who==5),('infielders\' hits, errors',m.pos_.between(3,6)&((m.hit==1)|(m.err==1)),o.who.between(2,5)&(o.hit|o.err)),('through',m.pos_>=7,o.who>=6),('... of them caught',(m.pos_>=7)&(m.hit==0)&(m.err==0),(o.who>=6)&~o.hit&~o.err),('... launch 5 to 10',(m.pos_>=7)&(m.launch_angle>=5),(o.who>=6)&(o.la>=4.5)),('... under 5',(m.pos_>=7)&(m.launch_angle<5),(o.who>=6)&(o.la<4.5))): print('  %-26s MLB %6.1f (%s) | ours %6.1f (%s) | on MLB\'s mix %6.1f'%(n,1000*k.mean(),' '.join('%.1f'%(1000*k[m.y==y].mean()) for y in Y),1000*q.mean(),O(q),1000*np.average(q,weights=W)))
