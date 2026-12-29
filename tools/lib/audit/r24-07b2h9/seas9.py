# 7b2h9 part 1: the slope in seasons already counted (seeds 631 to 634, rec9.js), each batter's own speed.   python3 -I -W ignore seas9.py   -> out/seas.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import lib9; from lib9 import *
L=[]
for s in (631,632,633,634): a=np.fromfile('/root/w/s9/hbfw-%d.f32'%s,'f4').reshape(-1,17).astype(float); L.append(pd.DataFrame(a,columns='ev la L code who park b outs v batter g x yy bunt t q ct'.split()).assign(s=s))
d=pd.concat(L,ignore_index=True); d=d[(d.park!=-1)&(d.park!=-3)&(d.bunt==0)].copy(); d['batter']+=d.s*1e5; d['R']=d.L==0; d['f1']=d.b%2; d['pos']=(d.who+1).astype(int); d['hit']=(d.code>=8)*1; d['inh']=((d.hit==1)&(d.pos<=6))*1; d['ofh']=d.hit-d.inh; d['y']=d.s; resid(d)
print('our seasons: low balls %d; hits of 100 %.1f, infield %.2f; batter speed 10 25 50 75 90 %s (MLB %s)'%(len(d),100*d.hit.mean(),100*d.inh.mean(),pc(d.v,'%.1f'),pc(Q.v.dropna(),'%.1f')))
for c in ('hit','inh','ofh'): print(c,'raw',sl(d,c,True),'one kind',sl(d,c),'by season',*[sl(d[d.s==s],c) for s in (631,632,633,634)])
print('by exit speed, infield:',*['%d-%d %s'%(*e,sl(d[(d.ev>=e[0])&(d.ev<e[1])],'inh')) for e in ((0,60),(60,70),(70,80),(80,90),(90,98),(98,125))]); print('by who, infield:',*['%s %s h%.1f'%(PN[p],sl(d[d.pos==p],'inh'),100*d[d.pos==p].inh.mean()) for p in (1,3,4,5,6)])
e=np.quantile(d.v,np.arange(0,1.01,.1)); t=np.digitize(d.v,e[1:-1]); print('tenths: v',*['%.1f'%d.v[t==k].mean() for k in range(10)],'| hits, one kind',*['%.1f'%(100*(d.r_hit[t==k].mean()+d.hit.mean())) for k in range(10)],'| infield',*['%.1f'%(100*(d.r_inh[t==k].mean()+d.inh.mean())) for k in range(10)])
