# 7b2f29 (698): the paper fit on t6's own balls: his level by speed and how the ball comes (three numbers, six rows), then air, then err. Writes arms/t7.json and /root/w/arms/t7.json.   python3 -I -W ignore fit29.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib29 import *
m,o=both29('t6'); w0=o.w.values; P=o.P.values; L=o.lost_p.values>0; hd=o.hd_p.values; ev=o.ev.values; HEo=(o.hit|o.err).values*1.
q=P&np.isin(o.kind,(2,3))&(o.drop_p==0).values&(hd>0); p0=np.minimum(.9,np.where(ev<60,.126,.868*np.exp(.0327*(ev-90)))*hd)
def wt(v,x): b=np.minimum(.9,np.exp(np.minimum(5,v[0]+v[1]*(ev-90)/10+v[2]*x))*hd); r=np.ones(len(o)); r[q&L]=(b/np.maximum(p0,1e-9))[q&L]; r[q&~L]=((1-b)/(1-p0))[q&~L]; return r
T=[rM(m,m.P&(m.lb==l)&(m.s2==s),HE) for l,s in SIX]; G=[P&((o.lb==l)&(o.s2==s)).values for l,s in SIX]
rows=lambda r:[100*(w0*r*HEo)[a].sum()/(w0*r)[a].sum() for a in G]; er=[np.hypot(t[1],100*np.sqrt(.12*(w0[a]**2).sum())/w0[a].sum()) for t,a in zip(T,G)]
print('six rows (launch under -35, -35, -15; under 70, 70 up): MLB',' '.join('%.1f(%.1f)'%(t[0],e) for t,e in zip(T,er)),'| t6',' '.join('%.1f'%v for v in rows(np.ones(len(o)))))
print('the ball at his stop on his balls, by launch band: height, before a bounce, fall/10, mph:',' | '.join(' '.join('%.2f'%np.average(o[c].values[q&(o.lb==l).values],weights=w0[q&(o.lb==l).values]) for c in ('up9','fly9','fall9','mph9')) for l in range(4)))
fit={}
for k in ('la','up','fly','fall'):
    x=o['x_'+k].values; z=min((least_squares(lambda v:[(a-t[0])/e for a,t,e in zip(rows(wt(v,x)),T,er)],s) for s in ([-1,.3,0],[-1,0,.5],[-1.5,.3,-.5])),key=lambda z:z.cost); fit[k]=z; print('%-5s misfit %5.1f | at %.4f v %.3f h %+.4f |'%(k,2*z.cost,np.exp(z.x[0]),z.x[1],z.x[2]),' '.join('%.1f'%v for v in rows(wt(z.x,x))))
ph=min(('up','fly','fall'),key=lambda k:fit[k].cost); k=ph if fit[ph].cost<=fit['la'].cost else 'la'; z=fit[k]; r=wt(z.x,o['x_'+k].values); w=w0*r
u=P&((o.lb==3)&(ev>=70)).values; c=(w*o.air.values)[u].sum()/w[u].sum(); air=1-.392/c
can=P&L&(o.clean>0).values&o.hit.values; a0=P&L&((o.lb==2)&(ev>=70)).values; share=(w*can)[a0].sum()/w[a0].sum(); low=P&(o.air>0).values
C=1000*((w*can).sum()+share*air*(w*low).sum())/w.sum(); fe=1000*(m.P&m.err&m.fe).mean(); err=fe/C
print('taken: %s | caught of his level balls %.1f -> air %.4f | MLB fielding errors %.2f of 1,000, balls lost that cost an out %.2f (knocked down: %.0f of 100, from lost flat balls) -> err %.4f'%(k,100*c,air,fe,C,100*share,err))
g=P&(ev<60); a=rM(m,m.P&(m.ev<60),HE); print('guard, under 60 mph: MLB %.1f (%.1f), t6 %.1f, paper %.1f'%(a[0],a[1],100*(w0*HEo)[g].sum()/w0[g].sum(),100*(w*HEo)[g].sum()/w[g].sum()))
A=json.load(open('/root/w/arms/t6.json')); A['BALL.misplay']['P'].update(by=dict(at=round(float(np.exp(z.x[0])),4),v=round(float(z.x[1]),4),h=round(float(z.x[2]),4),x=k),air=round(float(air),4),err=round(float(err),4))
for f in ('/root/w/arms/t7.json',os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])),'arms/t7.json')): json.dump(A,open(f,'w'))
