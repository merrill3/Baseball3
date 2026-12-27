# 4c: with every pitch's place moved by K feet a degree of crossing angle, what is left between the hands, by place and in all? (state.md 533a).   python3 -I handleft.py LIBDIR K years
import sys; sys.path.insert(0,sys.argv[1]); from lib4c import *; from contact import adj
K=float(sys.argv[2]); D=pd.concat([pd.read_pickle('/tmp/claude-0/s/436410762147/scratchpad/hang-%s.pkl'%y) for y in sys.argv[3].split(',')],ignore_index=True); D['u']=D.bat.astype('i8')*100+D.y-2000; s=D.groupby('u').L.nunique(); D['a']=D.a.clip(-8,8); D=D[~D.u.isin(s.index[s==2])&(D.t>=0)&D.z.notna()&D.in_.notna()&D.a.notna()]; D['sq']=100*D.ev/(1.23*D.bs+.2116*D.v*.915)
P=((-3,-.9),(-.9,-.6),(-.6,-.2),(-.2,.2),(.2,.6),(.6,.9),(.9,3))
for k in (0,K):
    for L in (True,False):
        q=D[D.L==L]; w,_=hold(q); i=(w>0)&q.sw.values; q=q[i]; w=w[i]; f=q.in_.values+k*q.a.values; key=((q.t.values*40+np.clip(((f+2)/.1).astype(int),0,39))*12+np.clip((q.z.values/.4).astype(int),0,11)); bk=np.clip((np.nan_to_num(q.bs.values,nan=70)-56)//3,0,11).astype(int); X=q.X.values&q.sq.notna().values&(q.bs.values>50)
        print('shift %.2f ft a degree, %s | '%(k,'left ' if L else 'right')+' '.join('%10s'%('%.1f..%.1f'%b) for b in P)+'     all')
        for t,v,kk,m in (('misses',q.miss.values*100.,key,np.ones(len(q),bool)),('squared up',q.sq.values*1.,key*12+bk,X),('exit speed',q.ev.values*1.,key,X),('bat speed',q.bs.values*1.,key,np.isfinite(q.bs.values)),('fouls a touch',q.foul.values*100.,key,~q.miss.values)):
            print('   %-14s'%t+' '.join('%+5.1f±%.1f '%adj(q[j],w[j],v[j],kk[j]) for j in [m&(f>=a)&(f<b) for a,b in P]+[m]))
        for t in range(7): j=(q.t.values==t)&X; print('   %s squared up %+.1f±%.1f exit %+.1f misses %+.1f'%(T[t],*adj(q[j],w[j],q.sq.values[j]*1.,(key*12+bk)[j]),adj(q[j],w[j],q.ev.values[j]*1.,key[j])[0],adj(q[q.t.values==t],w[q.t.values==t],q.miss.values[q.t.values==t]*100.,key[q.t.values==t])[0]),end=' |' if t<6 else '\n')
