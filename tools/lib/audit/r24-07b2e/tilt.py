# Part 1.5: the tilt in the rule. Flies 16 to 45, 80 up. mid = A + bat x ad + inside x ins - g(tilt) x (topped u + (under - topped) soft(u)) + c x (tan tilt - its mean), g = (1 - k) + k x tan(tilt) / its mean. How well do the hard flies land, by speed; within the same hitter; hitters under 100 balls; what tilt hard flies have.   python3 tilt.py
from cause import *
TM=raw.utl.mean(); 
def nll(D_,v,mode):   # mode: 0 plain, 1 tilt, 2 height in place of tilt
    A,bat,ins,und,sd=v[:5]; g=1.; c=0.
    if mode: x=D_.t if mode==1 else D_.zz; g=1-v[5]+v[5]*x; c=v[6]*(x-1)
    return D_,A+bat*D_.ad+ins*D_.ins-g*(S['topped']*D_.u+(und-S['topped'])*D_.su)+c,np.exp(sd+D_.ls)
def cost(v,D_,mode): D_,mid,e=nll(D_,v,mode); P=(1-D_.w)*(ndtr((D_.b-mid)/e)-ndtr((D_.a-mid)/e))+D_.w*D_.sa; return -np.log(np.maximum(np.where(D_.F,P,1-P),1e-9)).sum()
def mk(d): z=D(d); z.t=d.utl.values/TM; z.zz=(1-.35*(d.z.fillna(2.6).values-2.6)); return z
def told(d,v,mode):
    z=mk(d); mid,e=nll(z,v,mode)[1:]; r=[]
    air=1/(1+np.exp((10-d.la.values)/2)); sh=np.where(~d.R.values.astype(bool),.5,-.5)*((1-air)*S['left'][0]+air*S['left'][1]); K=(1-air)[:,None]*GR+air[:,None]*AI; j=np.arange(len(d)); st=S['stray']
    for x in D6: p=x-sh; i=np.clip(((p+45)//9).astype(int),0,9); y=K[j,i]+(p-FLD[i])/9*(K[j,i+1]-K[j,i]); y=np.where(p<-45,K[:,0]+p+45,np.where(p>45,K[:,10]+p-45,y)); r.append((1-z.w)*ndtr((y-mid)/e)+z.w*ndtr((x-st['mid'])/st['sd']))
    P=np.diff(np.array(r),axis=0); return P
if __name__=='__main__':
    a,b=raw[raw.y<2026],raw[raw.y==2026]; Z=mk(a); f={}
    for m,x0 in ((0,X0),(1,X0+[.8,0]),(2,X0+[.8,0])): f[m]=minimize(cost,x0,args=(Z,m),method='BFGS',options=dict(gtol=3)).x; print(['plain','tilt','height'][m],f[m].round(3),'%.0f'%cost(f[m],Z,m),'2026: %.0f'%cost(f[m],mk(b),m),flush=True)
    print('\nof 100 fair flies at 20 to 40, six parts, opposite to pulled')
    f['play']=np.array(X0)
    for yn,d0 in (('24-25',a),('26',b)):
        for lo,hi in ((86,92),(92,98),(98,104),(104,125),(98,125)):
            d=d0[d0.la.between(20,40)&(d0.ev>=lo)&(d0.ev<hi)]; q=d[d.fair]; print('%-6s %3d-%3d MLB   '%(yn,lo,hi),T(100*np.histogram(q.p,D6)[0]/(q.p.abs()<45).sum()),'| tan tilt %.3f, height %.2f, inside %.2f'%(d.utl.mean(),d.z.mean(),d.ins.mean()))
            for n,m in (('play',0),(0,0),(1,1),(2,2)): P=told(d,f[n],m).sum(1); print('               %-7s'%{'play':'in play',0:'refit',1:'tilt',2:'height'}[n],T(100*P/P.sum()))
