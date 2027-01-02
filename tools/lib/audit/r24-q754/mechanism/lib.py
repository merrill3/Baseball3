import numpy as np, json, os
from scipy.special import ndtr, ndtri
S=os.path.dirname(os.path.abspath(__file__))
T=json.load(open(S+'/tune.json')); SW=T['SWING']; H=SW['hit']; A=SW['along']; RAD=np.pi/180
NM='route game who high inn p R type mph ins z vaa vz bs dv dvT aa dep out0 out1 spot end x woff mean wide reach usual aim lk csd over meet sqh hz gs ne la ev ad tm'.split()+['balls','st','bytime','push','row']
def load(cache=True):
    p=S+'/sw.npy'
    if cache and os.path.exists(p): a=np.load(p)
    else:
        L=[]
        for s in (631,632,633,634):
            a=np.fromfile('/root/w/s749/joined3-%d.sw.f32'%s,'f4').reshape(-1,46).astype(np.float64); L.append(np.column_stack([a,np.full(len(a),s)]))
        a=np.vstack(L); np.save(p,a)
    d={k:a[:,i] for i,k in enumerate(NM)}; d['y']=a[:,46]; return d
def place(off,mean,sd,reach,more,wider,usual,aim,lk,csd,smul=1.0):
    up=mean>0
    F=lambda v: np.where(up,ndtr(-(v-mean)/sd),ndtr((v-mean)/sd))
    a=F(-reach); b=F(reach); B=H.get('broad') or [1,0]
    m=H['c1']*(usual+aim)+more-B[1]; s=H['s']*wider*B[0]*lk/T['BAT']['launchK']*smul
    Aq=ndtr((-H['R']-m)/s); Z=ndtr((H['R']-m)/s)
    q=np.where(np.abs(b-a)<1e-9,.5,np.clip((F(off)-a)/np.where(np.abs(b-a)<1e-9,1,b-a),0,1))
    v=m+s*ndtri(np.clip(Aq+q*(Z-Aq),1e-9,1-1e-9))
    D=H['draw']
    if D:
        k=(csd/T['BAT']['contactSd']/D['mid'])**D['pow']; t=np.minimum(1,(np.abs(v)-D['from'])/(H['R']-D['from']))
        v2=np.sign(v)*(D['from']+(H['R']-D['from'])*k*t/(1+(k-1)*t)); v=np.where(np.abs(v)>D['from'],v2,v)
    return np.clip(-v/H['R'],-.9995,.9995), q
def past_of(end,out1): return A['over']*end+A['climb']['fall']*np.maximum(0,out1-A['climb']['from'])-A['climb']['rise']*np.clip(out1-30,-20,20)
def keep(x,K=None):
    K=K or H['keep']; xr=x*H['R']; top=(len(K)>3)&(xr<K[0])
    w=np.where(top,K[3] if len(K)>3 else K[1],K[1]); p=np.where(top,K[4] if len(K)>3 else K[2],K[2])
    return 1/(1+np.abs((xr-K[0])/w)**p)
def collide(tilt,vb,va,down,up,spin):
    c=np.cos(tilt); n=np.sin(tilt)
    bx=-vb*np.cos(down*RAD); bz=-vb*np.sin(down*RAD); ax=va*np.cos(up*RAD); az=va*np.sin(up*RAD)
    bn=bx*c+bz*n; bt=-bx*n+bz*c; an=ax*c+az*n; at=-ax*n+az*c; w=np.maximum(0,an-bn)
    out=(1+H['q']+H['qs']*(160-(np.hypot(ax-bx,az-bz) if H.get('whole') else w)))*w; grip=H['grip']*(at-bt-spin); slip=np.clip(grip,-H['fric']*out,H['fric']*out)
    vn=bn+out; vt=bt+slip; ox=vn*c-vt*n; oz=vn*n+vt*c
    return np.arctan2(oz,ox)/RAD, np.hypot(ox,oz)
def closing(vb,va,down,up): return np.arctan2(vb*np.sin(down*RAD)+va*np.sin(up*RAD), vb*np.cos(down*RAD)+va*np.cos(up*RAD))
def physics(d,x,spot,end,gs,ne):
    vb=0.915*d['mph']; fall=-d['vaa']; spin=H['spin']*d['vz']; bat=d['bs']; climb=d['aa']
    line=closing(vb,bat,fall,climb); mla,mev=collide(np.arcsin(x)+line,vb,bat,fall,climb,spin); sla,sev=collide(line,vb,bat,fall,climb,spin)
    dh=d['hz']-T['BAT']['batSpeed']; along=np.exp(-SW['barrelCost']*dh); Y=SW['hard']; paid=bat-Y['rate']*Y['soft']*np.log1p(np.exp((d['dv']-Y['from'])/Y['soft']))
    top=H['top']*along*(SW['collision']*d['mph']*SW['plateShare']+(1+SW['collision'])*paid)
    sq=d['sqh']*np.exp(SW['barrelSlip']*dh); E=H['edge']
    offc=np.minimum(.95,sq*H['off']*np.maximum(0,1-mev/sev)**E['lose'])
    lossOver=np.where(x<0,1-np.minimum(E['most'],sq*E['over']*np.abs(x*H['R'])**E['pow']),1.)
    lossOff=np.clip(1-(1-offc)*lossOver,0,.95)
    hand=sq*A['hand']['size']*(np.maximum(0,A['hand']['from']-spot)/10)**A['hand']['pow']; tip=sq*A['lose']*end
    lossBar=np.minimum(.9,hand+tip)
    slip=np.where(x<0,np.exp(sq*H['slip'][0]*np.abs(x*H['R'])**H['slip'][1]*np.nan_to_num(gs)/2),1.) if H.get('slip') else 1.
    ev=top*(1-lossOff)*(1-lossBar)*slip+ne
    return dict(mla=mla,mev=mev,sev=sev,top=top,ev=ev)
