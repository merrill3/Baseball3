# Part 1.11: where does the rule in play miss on MLB's own hard FAIR flies (98 up, 20 to 40), past 30 the other way? Seen less told, of 100, by each input. And ours the same way (fielded less told; meant less told should be 0). And how far our flight turns a ball past what the rule takes out, by speed and launch.   python3 where.py
from lib7e import *
m=have(big()); m6=have(big((2026,))); o=our(*G4); o=o[o.meant>-900]
for d in (m,m6): d['depth']=d.intercept_ball_minus_batter_pos_y_inches
o['depth']=o.front; o['tl']=np.nan
P={}
for n,d,c in (('MLB',m,'p'),('26',m6,'p'),('ours',o,'p'),('ours meant',o,'meant')):
    z=d[HF(d)&d.fair&d.p.notna()].copy(); z['u']=z.la-z.aa; q=np.diff(cdf(z,D6),axis=0); z['t']=100*q[0]/q.sum(0); z['tp']=100*q[5]/q.sum(0); z['s']=100*(z[c]<-30); z['sp']=100*(z[c]>30); P[n]=z
G=dict(u=[-20,5,12,18,24,30,60],ad=[-60,-14,-6,1,8,15,60],ins=[-3,-.6,-.3,0,.3,.6,3],z=[0,1.9,2.2,2.5,2.8,3.1,5],tl=[0,26,30,34,38,42,80],ev=[98,100,102,104,106,109,125],la=[20,23,26,29,32,36,40],bat_speed=[50,70,72,74,76,78,99],release_speed=[60,82,86,90,93,96,110],depth=[-20,22,26,30,34,38,90],aa=[-60,4,8,12,16,20,60])
for k,e in G.items():
    print('\n%s %s'%(k,e))
    for n,z in P.items():
        if k=='tl' and n[:2]=='ou': continue
        c=pd.cut(z[k],e,labels=False); g=z.groupby(c); print('  %-10s share'%n,T(100*g.size()/len(z)),'| past 30 the other way seen',T(g.s.mean()),'told',T(g.t.mean()),'gap',T(g.s.mean()-g.t.mean()),'| pulled gap',T(g.sp.mean()-g.tp.mean()))
for R in (True,False): print('right' if R else 'left','| gap',T([(z.s-z.t)[z.R==R].mean() for z in P.values()]),'| pulled gap',T([(z.sp-z.tp)[z.R==R].mean() for z in P.values()]))
print('\nfielded less meant, mean, by where meant (-45 -30 -15 0 15 30 45), our fair balls'); f=o[o.fair&(o.meant.abs()<45)]
for l0,l1 in ((-10,8),(8,16),(16,22),(22,30),(30,40),(40,55)):
    for a,b in ((0,75),(75,86),(86,92),(92,98),(98,104),(104,125)): z=f[f.la.between(l0,l1)&(f.ev>=a)&(f.ev<b)]; print('  launch %3d %3d mph %3d %3d'%(l0,l1,a,b),T([(z.p-z.meant)[(z.meant>=x)&(z.meant<y)].mean() for x,y in zip(D6,D6[1:])]),'| past 30 the other way meant %.1f fielded %.1f; pulled %.1f %.1f'%(100*(z.meant<-30).mean(),100*(z.p<-30).mean(),100*(z.meant>30).mean(),100*(z.p>30).mean()))
