# Runners doubled off on MLB's own liners (10 to 25 degrees, runners on, under two out), MLB beside tosses (tossdp.js).   SCR=.. python3 ldread.py BALLS NAME=TOSS.f32 ..
import sys,numpy as np,pandas as pd; B=sys.argv[1]; b=pd.read_pickle(B+'.pkl').reset_index(drop=True); e=b.events.fillna(''); on=b.on_1b.notna()*1+b.on_2b.notna()*2+b.on_3b.notna()*4
def say(n,c,two,inf,on,ev):
    f=lambda k:'%4.1f'%(100*two[k].mean() if k.sum() else np.nan); print('%-5s caught by the infield %.1f of 100, outfield %.1f | doubled off, %% of those: infield %s outfield %s | infield by bases 1 2 12 3+ %s | under 90, 90 to 100, 100 up %s | doubled off for 100 liners %.2f'%(n,100*(c&inf).mean(),100*(c&~inf).mean(),f(c&inf),f(c&~inf),' '.join(f(c&inf&k) for k in(on==1,on==2,on==3,on>3)),' '.join(f(c&inf&k) for k in(ev<90,(ev>=90)&(ev<100),ev>=100)),100*(c&two).mean()))
two=e.isin(['double_play','sac_fly_double_play','triple_play']); say('MLB',e.isin(['field_out','sac_fly'])|two,two,b.hit_location<7,on,b.launch_speed)
for a in sys.argv[2:]:
    n,f=a.split('='); t=np.fromfile(f,'<f4').reshape(-1,22); t=t[t[:,1]==0]; i=t[:,0].astype(int); _,j=np.unique(i,return_index=True); t=t[j]; i=i[j]; c=(t[:,2]==3)|(t[:,2]==2); say(n,c,t[:,20]>0,t[:,3]<6,on.values[i],b.launch_speed.values[i])
