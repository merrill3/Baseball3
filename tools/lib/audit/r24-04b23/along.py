# Is what an early swing loses the place along the bat?  The ball's place on the bat's own line (side and front turned by the bat's direction), and the exit speed kept there beyond the collision's, by depth.   SCR=.. python3 along.py
import os,numpy as np,pandas as pd; S=os.environ['SCR']; d=pd.read_pickle(S+'/m/cause.pkl'); f=np.radians(-d.attack_direction); d['al']=d.side*np.cos(f)+d.front*np.sin(f); t=np.radians(d.swing_path_tilt)
P=lambda n,v,k='%6.2f':print('  %-26s'%n,' '.join((k%x) if np.isfinite(x) else '     .' for x in v)); E=[-9,30,34,38,42,46,50,54,58,99]
d=d[abs(d['miss'])<1.2]; print('balls met within 1.2 in of square; share of the collision\'s speed kept (median) by inches along the bat'); print(' '*28,' '.join('%6d'%x for x in E[:-1]))
for k in('fast','breaking','slow'):
    q=d[d.k==k]; c=pd.qcut(q.front,[0,.2,.4,.6,.8,.9,1],labels=False)
    for i in range(6): g=q[c==i]; b=pd.cut(g.al,E,labels=False); m=g.groupby(b).kept; P('%s depth %d'%(k,i+1),[m.median().get(j,np.nan) if m.size().get(j,0)>60 else np.nan for j in range(9)]); P('   share %',[100*(b==j).mean() for j in range(9)],'%6.1f')
    print('  place along the bat, mean by depth:',' '.join('%.1f (%.1f)'%(q.al[c==i].mean(),q.al[c==i].std()) for i in range(6)),'| kept',' '.join('%.3f'%q.kept[c==i].median() for i in range(6)))
x=d.sample(120000,random_state=1); z=[]
for w in np.arange(-.5,2.01,.25):
    a=x.side*np.cos(np.radians(-x.attack_direction)*1)+w*x.front*np.sin(np.radians(-x.attack_direction)); b=pd.qcut(a,40,labels=False); z.append((w,1-(x.kept-x.kept.groupby(b).transform('mean')).var()/x.kept.var()))
print('share of the spread of kept explained by side x cos + w x front x sin, by w:',' '.join('%.2f:%.3f'%a for a in z)); 
for n in('side','front','ins','attack_direction','attack_angle','bat_speed','miss'): b=pd.qcut(x[n],40,labels=False,duplicates='drop'); print(n,'%.3f'%(1-(x.kept-x.kept.groupby(b).transform('mean')).var()/x.kept.var()),end='  ')
print()
