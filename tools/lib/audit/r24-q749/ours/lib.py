import numpy as np, json, os
S='/tmp/claude-0/s/436410762147/scratchpad/v749/ours'
NM='route game who high inn p R type mph ins z vaa vz bs dv dvT aa dep out0 out1 spot end x woff mean wide reach usual aim lk csd over meet sqh hz gs ne la ev ad tm'.split()
IX={k:i for i,k in enumerate(NM)}
T=json.load(open(S+'/tune.json')); H=T['hit']; A=T['along']; RAD=np.pi/180
CUT=[17.8,24.0,28.4,32.9,39.6]; SC=[-.304,.168]
def load():
    L=[]
    for s in (631,632,633,634):
        a=np.fromfile('/root/w/s749/joined3-%d.f32'%s,'f4').reshape(-1,41).astype(np.float64); L.append(np.column_stack([a,np.full(len(a),s)]))
    a=np.vstack(L); d={k:a[:,i] for k,i in IX.items()}; d['y']=a[:,41]; return d
def collide(tilt,vb,va,down,up,spin):
    c=np.cos(tilt); n=np.sin(tilt)
    bx=-vb*np.cos(down*RAD); bz=-vb*np.sin(down*RAD); ax=va*np.cos(up*RAD); az=va*np.sin(up*RAD)
    bn=bx*c+bz*n; bt=-bx*n+bz*c; an=ax*c+az*n; at=-ax*n+az*c; w=np.maximum(0,an-bn)
    out=(1+H['q']+H['qs']*(160-(np.hypot(ax-bx,az-bz) if H['whole'] else w)))*w; grip=H['grip']*(at-bt-spin); slip=np.clip(grip,-H['fric']*out,H['fric']*out)
    vn=bn+out; vt=bt+slip; ox=vn*c-vt*n; oz=vn*n+vt*c
    return np.arctan2(oz,ox)/RAD, np.hypot(ox,oz)
def closing(vb,va,down,up): return np.arctan2(vb*np.sin(down*RAD)+va*np.sin(up*RAD), vb*np.cos(down*RAD)+va*np.cos(up*RAD))
def physics(d,gs=None):
    vb=0.915*d['mph']; fall=-d['vaa']; spin=H['spin']*d['vz']; bat=d['bs']; climb=d['aa']; x=d['x']
    line=closing(vb,bat,fall,climb); mla,mev=collide(np.arcsin(x)+line,vb,bat,fall,climb,spin); sla,sev=collide(line,vb,bat,fall,climb,spin)
    dh=d['hz']-T['BATbatSpeed']; along=np.exp(-T['barrelCost']*dh); Y=T['hard']; paid=bat-Y['rate']*Y['soft']*np.log1p(np.exp((d['dv']-Y['from'])/Y['soft']))
    top=H['top']*along*(T['collision']*d['mph']*T['plateShare']+(1+T['collision'])*paid)
    sq=d['sqh']*np.exp(T['barrelSlip']*dh); E=H['edge']
    offc=np.minimum(.95,sq*H['off']*np.maximum(0,1-mev/sev)**E['lose'])
    lossOver=np.where(x<0,1-np.minimum(E['most'],sq*E['over']*np.abs(x*H['R'])**E['pow']),1.)
    lossOff=np.clip(1-(1-offc)*lossOver,0,.95)
    hand=sq*A['hand']['size']*(np.maximum(0,A['hand']['from']-d['spot'])/10)**A['hand']['pow']; tip=sq*A['lose']*d['end']
    lossBar=np.minimum(.9,hand+tip)
    g=d['gs'] if gs is None else gs
    slip=np.where(x<0,np.exp(sq*H['slip'][0]*np.abs(x*H['R'])**H['slip'][1]*np.nan_to_num(g)/2),1.)
    ev=top*(1-lossOff)*(1-lossBar)*slip+d['ne']
    return dict(mla=mla,mev=mev,sev=sev,top=top,sq=sq,lossOff=lossOff,hand=hand,tip=tip,lossBar=lossBar,slip=slip,ev=ev)
def serr(v,y):  # mean and error by season
    m=[v[y==s].mean() for s in (631,632,633,634)]; return v.mean(), np.std(m,ddof=1)/2
