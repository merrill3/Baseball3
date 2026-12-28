# 7b2g7 part 2, read where the camera's error can't run away: launch -30 to 50, given sideways turn under 60. And a made-up world where the collision is the truth, with the camera's error put on.   python -W ignore mech2.py
from mech import *
def sub(q,di): return q.laj.between(-30,50).values&(abs(di-q.ad.values)<60)&(solve_e(q)<1)
def solve_e(q): return q._e.values
def given(q,ti): d,x,e=solve(q,ti); q['_e']=e; q['_x']=x; return d
def sz(q,di,k): p=like(q[k].reset_index(drop=True),[q.ad.values[k],(di-q.ad.values)[k]]); return p[1][3]
def world(q,s=1,eh=0.,c=1.,sd=9.,mid=13.):   # truth: q's own swings and places; the hang c times Savant's; direction = the collision's + middle + scatter
    r=np.random.default_rng(s); di=given(q,c*q.h.values); k=(q._e<1).values&(abs(di-q.ad)<75).values; w=q[k].reset_index(drop=True).copy(); w['off0']=di[k]+mid+r.normal(0,1,k.sum())*(sd+50*np.maximum(w.lost.values-.08,0)); w=w[(w.off0>w.lo)&(w.off0<w.hi)].reset_index(drop=True); n=len(w); w['aa']+=r.normal(0,3.6,n); w['ad']+=r.normal(0,3.8,n); w['h']+=r.normal(0,eh,n); return w
def read(l,q,grid=(.4,.6,.8,1.,1.2,1.4)):
    di=given(q,q.h.values); k=sub(q,di); D={c:given(q,np.clip(c*q.h.values,3,75)) for c in grid}; k&=np.all([abs(d-q.ad.values)<70 for d in D.values()],0); v=q[k].reset_index(drop=True); z=np.zeros(len(v)); ad=v.ad.values; b0=like(v,[z])[0]; o=[]
    F=[('points',[z,ad]),('level',[solve(v,z+3)[0]]),('all 32',[solve(v,z+32)[0]]),('scrambled',[solve(v,scr(v))[0]]),('own',[di[k]]),('own, sized',[ad,(di-q.ad.values)[k]]),('all 32, sized',[ad,solve(v,z+32)[0]-ad]),('scrambled, sized',[ad,solve(v,scr(v))[0]-ad])]
    for n,M_ in F: f,p=like(v,M_); o.append('%s %.0f (r %.3f%s)'%(n,1000*(b0-f),np.corrcoef(tmean(v,M_,p),v.off0)[0,1],', size '+T(p[3:],'%.2f') if len(p)>3 else ''))
    g=np.array([like(v,[D[c][k]])[0] for c in grid]); P=np.polyfit(grid,g,2); print('%-28s n %d | gain per 1,000: '%(l,len(v))+'; '.join(o)); print('      hang times Savant\'s %s: %s, best %.2f'%(T(grid,'%.1f'),T(1000*(g[3]-g),'%+.0f'),-P[1]/2/P[0] if P[0]>0 else np.nan)); return v,di[k]
if __name__=='__main__':
    for y in (2024,2025,2026): v,di=read('MLB %d'%y,mlbf((y,),n=40000)); 
    q=mlbf((2024,2025,2026),n=60000,s=2)
    for l,kw in (('world, truth 1',{}),('world, hang error 3',dict(eh=3.)),('world, hang .7 of it',dict(c=.7))): read(l,world(q,**kw))
    v,di=read('MLB all',mlbf(n=90000,s=5)); p=like(v,[di])[1]; e=v.off0.values-tmean(v,[di],p); print('left over (actual less told middle): sd %.1f'%e.std())
    for n,b,lab in (('turn',np.digitize(v.laj-v.aa,[-30,-12,5,20,35]),'to -30,-12,5,20,35,past'),('hang',np.digitize(v.h,np.quantile(v.h,[.2,.4,.6,.8])),'fifths, flat to steep'),('points',np.digitize(v.ad,AB),'to -16 .. past 22'),('hand',v.R.values*1,'left, right'),('speed',np.digitize(v.launch_speed,[75,85,95,102]),'to 75 85 95 102 past'),('height',np.digitize(v.z,ZB6),'to 1.9 2.4 2.9 past')): print('   by %-7s (%s): middle %s | sd %s'%(n,lab,T([e[b==i].mean() for i in np.unique(b)],'%+.1f'),T([e[b==i].std() for i in np.unique(b)],'%.1f')))
