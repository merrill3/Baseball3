# Step 4b15's first half: shared readers. pull: + is the pull side.   needs SCR (prep15.py's tables in SCR/m), numpy, pandas
import os,sys,numpy as np,pandas as pd; S=os.environ['SCR']
LB=[(-90,-40),(-40,-20),(-20,-5),(-5,5),(5,10),(10,18),(18,25),(25,32),(32,40),(40,50),(50,91)]; EB=[(0,75),(75,90),(90,100),(100,125)]; IB=[(-1.6,-.6),(-.6,-.2),(-.2,.2),(.2,.6),(.6,1.6)]; VB=[(70,80),(80,86),(86,92),(92,96),(96,104)]; KB=[('grounders',-91,10),('liners',10,25),('flies',25,50),('pop-ups',50,91)]
def mlb(ys,inplay=True):   # a bat under 50 mph is a tracking fault (.3 to .5 % of balls, and their bat directions run to 180 degrees): its bat numbers are blanked, the ball kept
    d=pd.concat([pd.read_pickle(f'{S}/m/mlb-{y}.pkl') for y in ys],ignore_index=True); d['bd']=-d.bd; bad=~(d.bat_speed>=50)|(d.bd.abs()>60); d.loc[bad,['bd','aa','tilt','depth','dx','bat_speed']]=np.nan
    if inplay: d=d[(d.inplay==1)&d.ev.notna()&d.la.notna()&(d.pull.abs()<60)]
    return d.reset_index(drop=True)
def parts(d): d['lm']=d.la.clip(-40,60); d['e']=(d.ev-88)/10; d['v9']=d.v-90; d['el']=d.e*d.lm/30; d['bl']=d.bd*d.lm/30 if 'bd' in d else 0; return d
def fit(q,c,y='pull'):
    q=q.dropna(subset=c+[y]); X=np.c_[np.ones(len(q)),q[c].values.astype(float)]; Y=q[y].values.astype(float); b,*_=np.linalg.lstsq(X,Y,rcond=None); r=Y-X@b; return dict(zip(['one']+c,b)),1-r.var()/Y.var(),r.std(),len(q)
def show(n,q,c,y='pull'): b,r,s,k=fit(q,c,y); print('  %-34s '%n+' '.join('%s %+.2f'%(a,b[a]) for a in ['one']+c)+'   explains %.0f %%, left %.1f, n %d'%(100*r,s,k)); return b
def spread(x): x=np.asarray(x,float); return '%6.1f %5.1f |%6.0f%6.0f%6.0f |%5.1f%5.1f'%(x.mean(),x.std(),*np.percentile(x,[10,50,90]),100*(x>15).mean(),100*(x<-15).mean())
