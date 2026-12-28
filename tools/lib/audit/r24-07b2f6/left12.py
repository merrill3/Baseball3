# 7b2f6 (567), 5b: the part that isn't the mix: where our season infielders stand against the tossed ones (feet out, degrees; middle and spread), who is on base, and the through share by base state, at our seasons' mix.   python3 -W ignore left12.py ARM-3 SEASON "SEEDS"
import sys; NM,SN,SE=sys.argv[1:4]; sys.argv=[sys.argv[0]]; from lib66 import *
FC='ev la sp pull L aa spinZ cutZ dragZ airZ park hit foul p hr hrh r pd t wall wallh fair half _'.split(); r_=[]
for s in SE.split():
    f=pd.DataFrame(np.fromfile('/root/w/r8/%s-%s.fly'%(SN,s),'f4').reshape(-1,24).astype('f8'),columns=FC); w=np.fromfile('/root/w/r8/%s-%s.who'%(SN,s),'f4').reshape(-1,8).astype('f8'); a=np.fromfile('/root/w/r8/%s-%s.ask'%(SN,s),'f4').reshape(-1,14).astype('f8'); f['pos']=w[:,0]+1; f['x'],f['yy'],f['tt']=w[:,2],w[:,3],w[:,1]
    for i,c in enumerate(AC): f['a_'+c]=a[:,i]
    r_.append(f[(f.foul==0)&(f.park!=14)&(f.la<10)])
s=pd.concat(r_,ignore_index=True); s['R']=s.L==0; s['b']=s.a_b; s['thru']=s.pos>=7; sg=np.where(s.L==1,1,-1); s['pdir']=grid(s)
o=toss(NM); o['pdir']=o.q; j=pd.read_pickle('/root/w/q.pkl'); o['aa']=j.aa.values[o.i.astype(int)]
for c in 'x3 y3 x4 y4 x5 y5 x6 y6'.split(): s[c]=s['a_'+c]
print('bases: empty, first only, other: MLB\'s balls %s; seasons %s'%tuple(f5([100*(d.b==0).mean(),100*(d.b==1).mean(),100*(d.b>1).mean()],'%5.1f') for d in (o,s)))
print('the bat\'s climb (aa) 10 25 50 75 90: toss %s | seasons %s'%(f5(o.aa.quantile(P5),'%5.1f'),f5(s.aa.quantile(P5),'%5.1f')))
for R in (True,False):
    for k,p in ((5,'3B'),(6,'SS'),(4,'2B'),(3,'1B')):
        z=[]
        for d in (o,s): q=d[(d.R==R)&(d.b==0)]; x,y=q['x%d'%k],q['y%d'%k]; z.append('%.1f ft (%.1f), %.1f deg (%.1f)'%(np.hypot(x,y).mean(),np.hypot(x,y).std(),np.degrees(np.arctan2(x,y)).mean(),np.degrees(np.arctan2(x,y)).std()))
        print('  %s %s nobody on: toss %s | seasons %s'%('LR'[R],p,*z))
E_=[-1,60,75,85,95,100,105,200]; La=[-91,-30,-15,-5,0,5,10.1]; Dd=np.r_[-60,np.arange(-42,43,6),60]
for d in (s,o): d['c']=np.digitize(d.ev,E_)*10000+np.digitize(d.la,La)*1000+np.digitize(d.pdir,Dd)+100*d.R
def gap(a,b,t):   # b reweighed to a's cells
    x=a.groupby('c').thru.agg(['mean','size']); y=b.groupby('c').thru.agg(['mean','size']); k=x.join(y,rsuffix='2',how='inner'); k=k[k.size2>=5]; print('  %-34s seasons less toss, same balls: %+.1f of 1,000 (balls %d)'%(t,1e3*np.average(k['mean']-k['mean2'],weights=k['size']),k['size'].sum()))
gap(s,o,'all'); [gap(s[s.b==0],o[o.b==0],'nobody on'),gap(s[s.b==1],o[o.b==1],'first only'),gap(s[s.b>1],o[o.b>1],'other')]
for a,b in ((-20,5),(5,8),(8,11),(11,14),(14,40)): gap(s[(s.aa>=a)&(s.aa<b)],o[(o.aa>=a)&(o.aa<b)],'the bat climbs %d to %d'%(a,b))
print('  seconds when an infielder has it, less our clock: toss %.3f, seasons %.3f'%tuple((d.t_-tt(np.c_[d.ev,d.la,np.hypot(d.x,d.yy)]))[d.pos.between(3,6)&(d.ev>80)].median() for d in (o.assign(t_=o.t),s.assign(t_=s.tt))))
