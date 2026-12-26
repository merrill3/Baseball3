# How often outfielders catch a ball by the seconds they have to spare (BALL.legs' run, no wall in it), at the wall and away from it: MLB's own chances (range.pkl) beside tosses (toss25.js) (state.md 521).   SCR=.. python3 spare.py BALLS NAME=TOSS.f32 ..
import sys; sys.path.insert(0,'tools/lib/audit/r24-04jb3'); sys.path.insert(0,'tools/lib/audit/r24-04b25'); import fitof as F; from read25 import *
E=[-.6,-.3,-.1,.1,.3,.5,.75,1,1.4,2,3,6]
def need(d,g): c=-np.cos(np.radians(g)); far=np.minimum(1,d/20); return .653+F.run(d-4.4,20,28.14)+far*np.where(c>0,.563*np.abs(c)**3.6,.184*np.abs(c)**1.7)
def mlb():
    r=pd.read_pickle(S+'/m/range.pkl'); r['z']=r.t-.427-need(r.d,F.side(r)); r['r']=np.hypot(r.lx,r.ly); return r
def ours(f,b,near=8):
    t=toss(f,b); t=t[(t.la>=8)&(t.hr==0)].copy(); w=t.wt>0; w&=(t.wt<=t['lt']+1e-6)   # wall on the fly
    for c,s in(('x0',np.sin),('y0',np.cos)): t[c]=np.where(w,t.fence*s(np.radians(t['ld'])),t.lr*s(np.radians(t['ld'])))
    t['T']=np.where(w,t.wt,t['lt']); t['wall']=(w|(t.fence-t.lr<near)).astype(int); P=np.stack([t[[a+'x',a+'y']].values for a in('lf','cf','rf')],1); d=np.hypot(P[:,:,0]-t.x0.values[:,None],P[:,:,1]-t.y0.values[:,None]); i=d.argmin(1); s=P[np.arange(len(t)),i]
    t['d']=d.min(1); t['lx'],t['ly'],t['sx'],t['sy']=t.x0,t.y0,s[:,0],s[:,1]; t['z']=t['T']-need(t.d,F.side(t)); t['out']=(t.caught==1)*(t.who>=6)*1; t=t[~((t.caught==1)&(t.who<6))]; t['r']=np.hypot(t.lx,t.ly); return t[(t.r>150)]
if __name__=='__main__':
    b=balls(sys.argv[1]); Z=[('MLB',mlb())]+[(a.split('=')[0],ours(a.split('=')[1],b)) for a in sys.argv[2:]]
    for n,d in Z: print(n,'chances',len(d),'at the wall %.3f'%d.wall.mean(),'all caught %.3f, at the wall %.3f'%(d.out.mean(),d[d.wall==1].out.mean()))
    for l,k in(('away from the wall',0),('at the wall',1)):
        print(l,'| caught, chances (share of all, in 1,000)')
        for a,z in zip(E,E[1:]): print('   %4.2f..%-4.2f'%(a,z),' | '.join('%s %.3f %6d %5.1f'%(n,q.out.mean(),len(q),1000*len(q)/len(d)) for n,d in Z for q in[d[(d.wall==k)&d.z.between(a,z,inclusive='left')]]))
