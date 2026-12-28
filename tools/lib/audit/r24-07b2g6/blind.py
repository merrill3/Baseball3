# 7b2g6: the chains on rows no link was sized on, by replay (not seasons), and g8 as played beside them.   python -W ignore blind.py LABEL:w1:w2 ..
from fit3 import *
Q=[.05,.1,.25,.5,.75,.9,.95]; ods=pd.concat([mlb6((y,),'shared',1) for y in (2024,2026)]); m25=mlb6((2025,),'shared')
def row(l,la,w,ev,ad,di,fr,c,u,z):
    f=c*w; h=lambda k:100*(f*k).sum()/f.sum(); print('%-10s fair launch %s | over 50 %.1f under 0 %.1f pop-up (over 60) %.1f | speed of touched 10 50 90 %s, of fair %s | fouls of 100 %.1f by depth %s by height %s | hard low fair, middle direction by hand all %s'%(l,T(wq(la,f+1e-12,Q),'%.0f'),h(la>50),h(la<0),h(la>60),T(wq(ev,w,[.1,.5,.9]),'%.0f'),T(wq(ev,f+1e-12,[.1,.5,.9]),'%.0f'),100-100*f.sum()/w.sum(),T([100-100*f[k].sum()/w[k].sum() for k in (np.digitize(fr,DB)==i for i in range(6))],'%.0f'),T([100-100*f[k].sum()/w[k].sum() for k in (np.digitize(z,ZB6)==i for i in range(4))],'%.0f'),T(wq(di,f*((la<10)&(ev>=85))+1e-12,[.1,.5,.9]),'%.0f')))
def mrow(l,q): e=(q.ev if 'ev' in q else q.launch_speed).fillna(75).values; row(l,q.la.values,q.w.values,e,q.ad.values,q.land.fillna(0).values,q.front.values,(q.c==2).values*1.,q.u.values,q.z.values)
mrow('MLB odd',ods); mrow('MLB 2025',m25)
gx=ours6('g8'); gx['u']=gx.la-gx.aa; E=tab(EVEN()); print('foul table, g8 as played: fit %.0f, 2025 %.0f'%((res2(*tab(gx),*E)**2).sum(),(res2(*tab(gx),*tab(m25))**2).sum())); mrow('g8 played',gx)
for a in ARG[1:]:
    l,w1,w2=a.split(':'); x,D,W=ready2(W1=ME6+'/out/w1-%s.json'%w1); V=dict(V0,**json.load(open(ME6+'/out/w2-%s.json'%w2))); p,g=pfoul(x,V); d,w=deal(x,V,g); n=len(d); r=np.random.default_rng(6); q=smear(d,x.ln.values,r); t=lambda s:np.tile(np.asarray(s),n)
    row(l,t(np.round(x.ln)),np.ones(n*len(x)),t(x.sp),t(x.ad),q.ravel(),t(x.front),t(1-p),t(x.u),t(x.z))
