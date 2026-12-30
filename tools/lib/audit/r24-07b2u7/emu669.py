# 7b2u7: 7b2u6's emulator (emu668.py: every recorded chance put through the race again, no new play) with STEAL.path and STEAL.adaptAt, the catchers' rows for both bases, and a played arm's tries with the last coin taken out.
import sys,os,json; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../r24-07b2u6']
import emu668 as E8; from emu668 import *; H=os.path.dirname(os.path.abspath(__file__))
def lev(n):         # an arm's levers; 7b2u6's a1 has no path or at: 90 ft, the whole answer before release (its reader's choice)
    f='%s/arms/l%s.json'%(H,n); f=f if os.path.exists(f) else '%s/../r24-07b2u6/arms/l%s.json'%(H,n); return dict(dict(path=90.,at=1.),**json.load(open(f)))
def emu(c,l,b):     # as emu668.emu, new form only
    f=l['feet']; k=b-1; v=c.v.values; ld=LEAD[b]+f*c.ld.values; dj=f*(c.j.values-.12); begin=1.05-l['run'][k]+dj; key=(l['path'],f); K=c.attrs.setdefault('K9',{})
    if key not in K: K[key]=(crun(l['path']-ld,v),crun(l['path']-ld,27.5))
    Rv,Ra=K[key]; ad=l.get('adapt',.8)*(Ra-Rv); tr=begin+Rv+ad; bs=np.maximum(1.05+c.fl+c.xfer+c.thr,c['cov']).values; fl=(c.fl+c.dfl).values; bt=np.maximum(1.05+fl+c.xfer+c.thrT,c['cov']).values; err=.8*c.judge.values*c.ze.values
    s1,s2=l['sd']*l['seen']**.5,l['sd']*(1-l['seen'])**.5; early=s1*c.z1.values+s2*c.z2.values; L=TAG+l['level'][k]-tr; p=ndtr((bs+L+s1*c.z1.values+err)/np.hypot(l['after'][k],s2)); pout=ndtr(-(bt+L+early)/l['after'][k])
    r,mn,fu=RATE[b]; g=np.where(p<mn,0,r*np.minimum(1,(p-mn)/(fu-mn)))*np.exp(l['green']*(v-27.5)+l['habit']*c.z.values)
    t0=1.05-begin+early; tq=t0-l['at']*ad; gain=dist(tq,v); return dict(g0=g,pout=pout,gain=gain,T2=ld+gain,d=l['path']-ld-dist(tq+fl,v),pop=(c.xfer+c.thrT).values,gainA=dist(t0,v))
def wls(X,y,w): A=X*(w**.5)[:,None]; b=np.linalg.lstsq(A,y*w**.5,rcond=None)[0]; r=(y-X@b)*w**.5; return b,np.sqrt((r*r).sum()/(len(y)-X.shape[1])*np.diag(np.linalg.inv(A.T@A)))
def catrows(n,cs,pop,d,sp,least):    # by catcher-season (cs of 100): his tenth and a foot at the catch, held together with runners' speed; the distance on his time, a tenth
    q=np.asarray(n)>=least; n,cs,pop,d,sp=[np.asarray(x,float)[q] for x in (n,cs,pop,d,sp)]; o=np.ones(len(n)); b,s=wls(np.column_stack([o,pop,d,sp]),cs,n); a,e=wls(np.column_stack([o,pop]),d,n); return dict(tenth=(-b[1]/10,s[1]/10),foot2=(b[2],s[2]),dpop=(a[1]/10,e[1]/10))
LEAST={1:15,2:4}
def erows(c,e,w,b): # rows() of emu668 and the catchers' three
    r=rows(c,e,w); k=c.attrs.get('ck')
    if k is None: k=c.attrs['ck']=pd.factorize(c.c.astype(str)+'/'+c.y.astype(str))[0]
    n=np.bincount(k,w); A=lambda x:np.bincount(k,w*x)/np.maximum(n,1e-9); q=catrows(n,A(100*e['pout']),A(e['pop']),A(e['d']),A(c.v.values),LEAST[b]); r.update({x:y[0] for x,y in q.items()}); return r
def tries(D,arm,S,l,t=None):   # the tries as played: gain, T2, distance at the catch, his time and (new form) the chance he was out before the last coin
    t=load(D,arm,S)[1] if t is None else t
    if l is None: f=lambda x,v:run(np.maximum(x,0),v); o=1.05-t.start; sec=t.base.map(SEC); pa=90.
    else: f=dist; pa=l['path']; fr=pa-t.lead; o=1.05-t.start-l['at']*.8*(crun(fr,27.5)-crun(fr,t.v)); sec=0; t['pout']=ndtr(-(t.margin+t.base.map({1:l['level'][0],2:l['level'][1]}))/t.base.map({1:l['after'][0],2:l['after'][1]}))
    t['gain']=f(o,t.v)+sec; t['T2']=t.lead+t.gain-sec; t['d']=pa-t.lead-f(o+t.fl,t.v); t['pop']=t.xfer+t.thr; return t
def played(t,b,col='out'):     # a base's catchers' rows from tries
    g=t[t.base==b].groupby(['y','c']).agg(n=('out','size'),cs=(col,'mean'),pop=('pop','mean'),d=('d','mean'),sp=('v','mean')); return catrows(g.n,100*g.cs,g['pop'],g.d,g.sp,LEAST[b])
def mlbcat(b):
    c=tab('cat','%dB'%(b+1),''); c=c[c.y<2026][['sb_attempts','n_cs','pop_time','runner_distance_from_second','seasonal_runner_speed']].dropna(); return catrows(c.sb_attempts,100*c.n_cs/c.sb_attempts,c.pop_time,c.runner_distance_from_second,c.seasonal_runner_speed,LEAST[b])
