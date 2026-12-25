# hrdiag.py's tables for a trial season of ours (state.md 510a).   python3 hrours.py DIR ARM-SEED [ARM.json with SWING.dir]
#   Bat's rise = launch less lift. Its direction: from depth and side by the arm's rule; its own scatter is drawn from what the ball's scatter says (only the sum is recorded). Without SWING.dir: no direction.
import sys,json,numpy as np,pandas as pd
D,n=sys.argv[1:3]; F='sw t b s L v inn z offq u lift la ev top depth tm path n15 noise pull'.split(); d=pd.DataFrame(np.fromfile(f'{D}/{n}.s15','<f4').reshape(-1,20),columns=F); b=np.fromfile(f'{D}/{n}.bip','<f4').reshape(-1,17)
ev=np.round(np.maximum(20,d.ev.values),1).tolist(); la=np.round(np.clip(d.la.values,-80,89),1).tolist(); m=[-1]*len(ev); i=0 # both are in order; the season's file is rounded to .1 (as bendmap.py)
for j,(x,y) in enumerate(zip(b[:,0].tolist(),b[:,1].tolist())):
    q=i
    while q<min(i+400,len(ev)) and not(abs(ev[q]-x)<.06 and abs(la[q]-y)<.06): q+=1
    if q<min(i+400,len(ev)): m[q]=j; i=q+1
d['play']=[x>=0 for x in m]; d['spray']=[b[x,3] if x>=0 else np.nan for x in m]; d['hr']=[x>=0 and b[x,5]==11 for x in m]; print('=====',n,len(d),'met fair;',len(b),'in play;',int(d.play.sum()),'matched; homers',int((b[:,5]==11).sum()),'matched',int(d.hr.sum()))
d['rise']=d.la-d.lift; d['miss']=d.lift; d['mph']=d.ev; C=['rise','miss','mph','spray']
if len(sys.argv)>3:
    R=json.load(open(sys.argv[3]))['SWING.dir']; q=d.lift.clip(-70,70); s2=(R['bat']*R['batSd'])**2; own=R['sd']+R['wide']*q*q/1000; g=np.random.default_rng(1); sh=s2/(s2+own**2) # the soft and noise factors scale both alike
    x=-d.n15; d['dir']=R['per']*(d.depth-R['at'])+R['foot']*d.inn+R['mean']; tot=d.noise; d['dir']+=(x*sh+g.normal(0,1,len(d))*tot*np.sqrt(sh*(1-sh)))/R['bat']; C.insert(0,'dir')
    # the outgoing scatter is widened by speed lost; the bat's own part is not: hold it at its size
    f=d.dir-(R['per']*(d.depth-R['at'])+R['foot']*d.inn+R['mean']); d['dir']-=f*(1-np.minimum(1,np.sqrt(s2+own**2)/tot))
a=d[d.la.between(20,35)]; f=a[a.play].copy(); print('fair or caught at 20 to 35:',len(f),'| %.1f %% of balls in play'%(100*len(f)/len(b))); print(f[C].corr().round(2).to_string()); h98=f.mph>=98
def q(g): t=pd.DataFrame({'n':g.size(),'share %':100*g.size()/len(f),'mph':g.mph.mean(),'90th':g.mph.quantile(.9),'rise':g.rise.mean()}); t=t.assign(dir=g.dir.mean()) if 'dir' in f else t; return t.assign(miss=g.miss.mean(),h98=100*g.mph.agg(lambda x:(x>=98).mean()),spray=g.spray.mean(),HR=100*g.hr.mean()).round(1)
B=[-90,-15,15,25,90]; t=q(f.groupby(pd.cut(f.spray,B),observed=True)); t['HR of 98+']=(100*f[h98].groupby(pd.cut(f.spray[h98],B),observed=True).hr.mean()).round(1); print('2 by side'); print(t.to_string())
if 'dir' in f:
    E=[-90,-10,-2,6,14,90]; print('3 by bat direction'); print(q(f.groupby(pd.cut(f.dir,E),observed=True)).to_string()); h=a[a.mph>=98]; g=h.groupby(pd.cut(h.dir,[-90,0,8,16,90]),observed=True).play; print('5 98+ mph past a line, %:',(100-100*g.mean()).round(1).tolist(),'balls',g.size().tolist(),'| all %.1f'%(100-100*h.play.mean()))
