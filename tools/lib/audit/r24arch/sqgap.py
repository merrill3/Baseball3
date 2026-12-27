# 4c: what is left of the hand in exit speed at the same bat speed, pitch speed, type, place and launch: its whole curve (state.md 533a).   python3 -I sqgap.py LIBDIR(r24-04c) DIR@years
import sys; sys.path.insert(0,sys.argv[1]); from lib4c import *; from contact import adj
x,_,y=sys.argv[2].partition('@'); D=load(x,[int(k) for k in y.split(',')]); D=D[(D.t>=0)&~D.switch&D.z.notna()&D.in_.notna()]
D['sq']=100*D.ev/(1.23*D.bs+.2116*D.v*.915)
print('squared up: exit speed as a share of the most this swing and pitch can give. Opposite hand less same; same hitters, type, place, strikes; then bat speed (2 mph) held too')
for L in (True,False):
    q=D[D.L==L]; w,_=hold(q); i=(w>0)&q.X.values&q.sq.notna().values&(q.bs.values>50); q=q[i]; w=w[i]; key=((q.t.values*49+cell(q))*3+q.s.values)*12+np.clip((q.bs.values-56)//3,0,11).astype(int); n='left ' if L else 'right'
    s=q.sq.values; o=~q.same.values
    print('\n%s all %+.2f±%.2f points of squared up (1 point is about 1 mph)'%(n,*adj(q,w,s,key)))
    print('  share of balls by squared up  '+' '.join('%8s'%('%d-%d'%b) for b in ((0,50),(50,60),(60,70),(70,80),(80,90),(90,95),(95,120))))
    B=[(s>=a)&(s<b) for a,b in ((0,50),(50,60),(60,70),(70,80),(80,90),(90,95),(95,120))]
    print('  same hand, %                  '+' '.join('%8.1f'%(100*np.average(b[~o],weights=w[~o])) for b in B)); print('  opposite less same, points    '+' '.join('%+8.1f'%adj(q,w,b*100.,key)[0] for b in B))
    LA=((-90,-25),(-25,-10),(-10,0),(0,8),(8,16),(16,24),(24,32),(32,45),(45,90)); la=q.la.values
    print('  by launch                     '+' '.join('%8s'%('%d..%d'%b) for b in LA)); r=[adj(q[j],w[j],s[j],key[j]) for j in ((la>=a)&(la<b) for a,b in LA)]; print('  opposite less same            '+' '.join('%+8.1f'%z[0] for z in r)); print('  error                         '+' '.join('%8.1f'%z[1] for z in r))
    print('  by type                       '+' '.join('%8s'%k for k in T)); r=[adj(q[j],w[j],s[j],key[j]) for j in (q.t.values==k for k in range(8))]; print('  opposite less same            '+' '.join('%+8.1f'%z[0] for z in r)); print('  error                         '+' '.join('%8.1f'%z[1] for z in r))
    f=q.in_.values; P=((-3,-.6),(-.6,-.2),(-.2,.2),(.2,.6),(.6,3)); print('  by place, away to inside      '+' '.join('%8s'%('%.1f..%.1f'%b) for b in P)); r=[adj(q[j],w[j],s[j],key[j]) for j in ((f>=a)&(f<b) for a,b in P)]; print('  opposite less same            '+' '.join('%+8.1f'%z[0] for z in r)); print('  error                         '+' '.join('%8.1f'%z[1] for z in r))
    dp=q.iy.values; g=np.nanpercentile(dp,[0,20,40,60,80,100]); r=[adj(q[j],w[j],s[j],key[j]) for j in ((dp>=g[k])&(dp<g[k+1]) for k in range(5))]; print('  by depth, deep to far out     '+' '.join('%+8.1f'%z[0] for z in r)+'   edges in '+str(g.round(0)))
    ad=q.ad.values*1.; g=np.nanpercentile(ad,[0,20,40,60,80,100]); r=[adj(q[j],w[j],s[j],key[j]) for j in ((ad>=g[k])&(ad<g[k+1]) for k in range(5))]; print('  by bat direction, fifths      '+' '.join('%+8.1f'%z[0] for z in r)+'   edges deg '+str(g.round(0)))
    m=q.t.values<8; print('  swing path tilt %+.2f, attack angle %+.2f, bat direction %+.2f, depth in %+.2f, speed at the bat %+.2f'%tuple(adj(q,w,v.values.astype(float),key)[0] for v in (q.tilt,q.aa,q.ad,q.iy,q.v)))
