# Part 1.6: on top of the refit (or the tilt), let the terms bend with speed or with the share kept (z: standard score): each term x (1 + a z), middle + c z, log width + d z. What it gains, 2026 unseen, and what it tells past 30 the other way and past 30 pulled on hard flies.   python3 bend.py
from tilt import *
B4=[(98,104),(104,125),(98,125)]; N7='under inside bat mid sd map'.split()
def set_(d,v,tilt,c,free):   # v: A bat ins und sd [k c] then the bends in `free`
    z=mk(d); z.d=d; return z
def parts2(D_,v,tilt,c,free):
    n=5+2*tilt; b=dict(zip(free,v[n:])); s=D_.c[c] if c else 0.; g=1.; k=0.
    if tilt: g=1-v[5]+v[5]*D_.t; k=v[6]*(D_.t-1)
    B=lambda q:np.maximum(.05,1+b.get(q,0)*s); mid=v[0]+v[1]*B('bat')*D_.ad+v[2]*(1+b.get('inside',0)*s)*D_.ins-g*B('under')*(S['topped']*D_.u+(v[3]-S['topped'])*D_.su)+k+b.get('mid',0)*s; m0=np.exp(v[4]+D_.ls+b.get('sd',0)*s); f=1/B('map') if 'map' in b else 1.
    return mid*f,m0*f   # map: how far the curved map is stretched
def cost2(v,D_,*a): mid,e=parts2(D_,v,*a); P=(1-D_.w)*(ndtr((D_.b-mid)/e)-ndtr((D_.a-mid)/e))+D_.w*D_.sa; return -np.log(np.maximum(np.where(D_.F,P,1-P),1e-9)).sum()
def told2(d,v,*a):
    z=mk(d); mid,e=parts2(z,v,*a); air=1/(1+np.exp((10-d.la.values)/2)); sh=np.where(~d.R.values.astype(bool),.5,-.5)*((1-air)*S['left'][0]+air*S['left'][1]); K=(1-air)[:,None]*GR+air[:,None]*AI; j=np.arange(len(d)); st=S['stray']; r=[]
    for x in D6: p=x-sh; i=np.clip(((p+45)//9).astype(int),0,9); y=K[j,i]+(p-FLD[i])/9*(K[j,i+1]-K[j,i]); y=np.where(p<-45,K[:,0]+p+45,np.where(p>45,K[:,10]+p-45,y)); r.append((1-z.w)*ndtr((y-mid)/e)+z.w*ndtr((x-st['mid'])/st['sd']))
    return np.diff(np.array(r),axis=0)
a,b=raw[raw.y<2026],raw[raw.y==2026]; Za,Zb=mk(a),mk(b)
def line(d,v,*k): P=told2(d,v,*k).sum(1); return 100*P/P.sum()
def sel(d,lo,hi): return d[d.la.between(20,40)&(d.ev>=lo)&(d.ev<hi)&d.fair]
def go(k):
    n,tilt,c,free=k; r=minimize(cost2,X0+[.846,2.2]*tilt+[0]*len(free),args=(Za,tilt,c,free),method='BFGS',options=dict(gtol=3,maxiter=80)); v=r.x; o='%-34s 24-25 %7.0f 26 %7.0f |'%(n,r.fun,cost2(v,Zb,tilt,c,free))
    for d in (a,b): o+=' past 30, 86 92 98 104: '+T([line(sel(d,x,y),v,tilt,c,free)[0] for x,y in ((86,92),(92,98),(98,104),(104,125))])+' | 98 up '+T(line(sel(d,98,125),v,tilt,c,free))+' |'
    return o+' '+str(v.round(3).tolist())
JOBS=[('plain',0,None,[]),('tilt',1,None,[])]+[('%s, %s: %s'%(('plain','tilt')[t],c,'+'.join(f)),t,c,f) for t in (1,) for c in ('speed','share kept') for f in (['under','inside','mid'],['under'],['inside'],['sd'],['bat'],['map'],['under','inside','bat','mid','sd'])]
if __name__=='__main__':
    for d in (a,b): print('MLB'.ljust(62)+' past 30, 86 92 98 104: '+T([100*(sel(d,x,y).p<-30).mean() for x,y in ((86,92),(92,98),(98,104),(104,125))])+' | 98 up '+T(100*np.histogram(sel(d,98,125).p,D6)[0]/(sel(d,98,125).p.abs()<45).sum()))
    with Pool(4) as P:
        for o in P.imap(go,JOBS): print(o,flush=True)
