# Is a ball met out front topped more? Every ball hit (fair and foul, tracked): launch less the bat's angle by the bat's direction, by depth, and by feet inside, MLB and ours.   SCR=.. RULE=.. python3 roll15d.py FIT.json
from sim15d import *; from dir15d import con
d=con(); R=json.load(open(os.environ['RULE'])); c=C.rows(); p=d0p(dict(P0)); p.update(json.load(open(sys.argv[1]))); vv=prep(c); o=play(vv,p,R); L=np.where(abs(o['rel'])>90,np.sign(o['rel'])*(180-abs(o['rel'])),o['rel']); L=o['el']-o['at']
g=np.random.default_rng(1); a=o['bd']+g.normal(0,p['bsd'],len(L))
def tab(n,x,u,xo,uo,E):
    print(n,E)
    for t,x_,u_ in(('MLB ',x,u),('ours',xo,uo)): k=np.digitize(x_,E); print('  ',t,'n%',(100*np.bincount(k,minlength=len(E)+1)/len(k)).round(0).astype(int),'mean',(np.bincount(k,u_,len(E)+1)/np.maximum(np.bincount(k,minlength=len(E)+1),1)).round(1),'25 50 75',' '.join('/'.join('%.0f'%q for q in np.percentile(u_[k==i],[25,50,75])) for i in range(len(E)+1)))
u=d.u.values; m=np.isfinite(d.front.values)
tab('bat direction',d.a.values,u,a,L,[-20,-12,-6,0,6,12,20]); tab('depth',d.front.values[m],u[m],o['dep'],L,[16,22,26,30,34,38,44]); tab('feet inside',d.inn.values,u,vv['ins'],L,[-.7,-.4,-.1,.2,.5]); tab('attack angle',d.attack_angle.values,u,o['at'],L,[-6,0,4,8,12,16,22])
X=np.c_[np.ones(m.sum()),d.front.values[m]-30,d.inn.values[m],d.plate_z.values[m]-2.4,d.attack_angle.values[m]-9]; w=abs(u[m])<60; ok=w&np.isfinite(X).all(1); print('MLB  u on depth, inside, height, attack',np.linalg.lstsq(X[ok],u[m][ok],rcond=None)[0].round(2))
X=np.c_[np.ones(len(L)),o['dep']-30,vv['ins'],vv['z']-2.4,o['at']-9]; w=abs(L)<60; print('ours',np.linalg.lstsq(X[w],L[w],rcond=None)[0].round(2))
for t in T:
    j=(d.t.values==t)&m&(abs(u)<60); q=np.polyfit(d.front.values[j]-30,u[j],1); i=(o['t']==T.index(t))&(abs(L)<60); r=np.polyfit(o['dep'][i]-30,L[i],1); print(t,'u by depth: MLB %.2f an inch at %.1f, ours %.2f at %.1f'%(q[0],q[1],r[0],r[1]))
