# 4c: the hand's gap in squared-up contact by place, and what goes with it: bat speed, where the ball is met from the body, launch, misses, fouls (state.md 533a).   python3 -I sqplace.py LIBDIR NAME=DIRS[@years] ..
import sys; sys.path.insert(0,sys.argv[1]); from lib4c import *; from contact import adj
P=((-3,-.9),(-.9,-.6),(-.6,-.2),(-.2,.2),(.2,.6),(.6,.9),(.9,3))
for a in sys.argv[2:]:
    n,x=a.split('='); x,_,y=x.partition('@'); D=load(x,[int(k) for k in y.split(',')] if y else None); D=D[(D.t>=0)&~D.switch&D.z.notna()&D.in_.notna()]; D['sq']=100*D.ev/(1.23*D.bs+.2116*D.v*.915)
    for L in (True,False):
        q=D[D.L==L]; w,_=hold(q); i=(w>0)&q.sw.values; q=q[i]; w=w[i]; f=q.in_.values; fine=np.clip(((f+2)/.1).astype(int),0,39); zz=np.clip((q.z.values/.4).astype(int),0,11)
        key=(q.t.values*40+fine)*12+zz; bk=np.clip((np.nan_to_num(q.bs.values,nan=70)-56)//3,0,11).astype(int); X=q.X.values&q.sq.notna().values&(q.bs.values>50); ix=q.ix.values.astype(float); iy=q.iy.values.astype(float); kx=np.clip(np.nan_to_num(ix/1.5,nan=0)+30,0,59).astype(int); ky=np.clip(np.nan_to_num(iy/4,nan=0),0,14).astype(int)
        print('\n%s %s  away to inside, feet  '%(n,'left' if L else 'right')+' '.join('%9s'%('%.1f..%.1f'%b) for b in P)+'     all')
        def row(t,v,k,m,s=1):
            r=[adj(q[j],w[j],v[j],k[j]) for j in [m&(f>=a)&(f<b) for a,b in P]+[m]]; print('  %-34s'%t+' '.join('%+5.1f±%.1f'%z for z in r))
        c=key*12+bk
        row('squared up',q.sq.values*1.,c,X); 
        if np.isfinite(ix).mean()>.1:
            row('ball from the body, sideways in',ix,key,X&np.isfinite(ix)); row('.. out front, in',iy,key,X&np.isfinite(iy)); h=X&np.isfinite(ix)&np.isfinite(iy); row('squared up, both of those held',q.sq.values*1.,((((q.t.values*60+kx)*15+ky)*12+zz)*12+bk),h)
        row('squared up, launch held',q.sq.values*1.,c*19+np.clip((np.nan_to_num(q.la.values)+90)/10,0,18).astype(int),X)
        row('bat speed',q.bs.values*1.,key,np.isfinite(q.bs.values)); row('misses, points',q.miss.values*100.,key,np.ones(len(q),bool)); row('swing path tilt',q.tilt.values*1.,key,np.isfinite(q.tilt.values.astype(float)))
        row('exit speed',q.ev.values*1.,key,X)
