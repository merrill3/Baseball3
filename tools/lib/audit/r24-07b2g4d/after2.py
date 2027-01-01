# 7b2g4d (737): chosen AFTER part 1 was seen: our glanced balls with the losses a ball in play pays (the engine writes the bare collision's speed on them).   python3 -I -B -W ignore after2.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib737 import *
a,f,o=mlb(),fouls(),us(); bips(o,a); G=a.game.nunique(); g=o.groupby('y').game.nunique().sum(); q=o[NM].copy(); q['la']=o.la0; q.values.astype('f4').tofile(W+'/inp.f32'); np.zeros((len(q),2),'f4').tofile(W+'/mvp.f32')
subprocess.check_call(['node',HD+'/coll737.js',W+'/inp.f32',W+'/mvp.f32',W+'/outp.f32'],env=dict(os.environ,PAID='1')); ev=np.fromfile(W+'/outp.f32','f4').reshape(3,-1)[1].astype(float)
gl=(o.route<3).values; print('glanced, exit speed 10 25 50 75 90: as written',T(np.percentile(o.ev[gl],Q)),'| with the losses',T(np.percentile(ev[gl],Q)),'| MLB fouls, tracked',T(np.percentile(f.ev.dropna(),Q)),'| ours, all fouls as written',T(np.percentile(o.ev[~o.fair],Q)),'| with the losses',T(np.percentile(ev[(~o.fair).values],Q)))
o['ev2']=np.where(gl,ev,o.ev); t=f[['la','ev']].notna().all(axis=1); w=1/t.mean(); un=(~t).sum()/G
for lo,hi,n in LG+((-99,99,'all'),):
    m=lambda q,e0=95,e1=199,v='ev':(q[v]>=e0)&(q[v]<e1)&(q.la>=lo)&(q.la<hi); x,y=m(a).sum()/G,m(f).sum()/G; k=m(o,v='ev2'); u=o.fair[k].sum()/g; s=k.sum()/g; r=[100*(1-o[m(o,e0,e1,'ev2')].fair.mean()) for e0,e1 in ((-9,65),(65,75),(75,85),(85,95),(95,199),(95,105))]
    print('  %-9s 95 up touched, in play: MLB %.1f %.1f | ours %.1f %.1f | foul of 100 by exit speed (under 65, 75, 85, 95, up; 95 to 105)'%(n,x+w*y,x,s,u),T(r))
print('if every untracked MLB foul were 95 up, MLB would touch %.1f a game'%(m(a).sum()/G+m(f).sum()/G+un))
