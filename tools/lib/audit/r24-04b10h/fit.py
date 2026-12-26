# 4b10h: the exit-speed refit on paper: P2's balls in play (rec10h.js, paired dice) under new numbers, to MLB's exit speeds by kind and direction and to what a mph of usual bat speed changes along the squared-up curve.   fit.py REC,REC IN.json OUT.json FREE [ON=REC..]   FREE: letters of b (barrelCost) k (barrelSlip) t (hit.top) h (hand.size) l (along.lose) o (hit.off) v (edge.over) e (along.end.0) f (hand.from)
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-04b10d'); from swings import *; import ours; from scipy.special import ndtr; from scipy.optimize import least_squares
rec,inp,out,free=sys.argv[1:5]; COL='t in_ z v tm la pull id game dbs sqr bat ev'.split(); D7=['sq']+['d'+c for c in 'thlovefx']; STEP=dict(x=.1,t=.02,h=-.05,l=.1,o=.1,v=.02,e=1.,f=-1.5); KEY=dict(x='SWING.hit.edge.lose',b='SWING.barrelCost',k='SWING.barrelSlip',t='SWING.hit.top',h='SWING.along.hand.size',l='SWING.along.lose',o='SWING.hit.off',v='SWING.hit.edge.over',e='SWING.along.end.0',f='SWING.along.hand.from'); NOW=dict(x=.538,b=.003,k=0,t=1.035,h=.1589,l=.4268,o=.4979,v=.0682,e=47.9002,f=37.6641); PRI=dict(x=.1,b=.0015,k=.02,t=.01,h=.05,l=.1,o=.1,v=.02,e=1.,f=1.5)
_A=json.load(open(inp)); [NOW.__setitem__(c,_A[KEY[c]]) for c in KEY if KEY[c] in _A]; NOW['e']=_A.get('SWING.along.end',[NOW['e']])[0]      # the numbers the recording was made with
def read(*fs):
    L=[]
    for i,p in enumerate(fs): a=np.fromfile(p,np.float32).reshape(-1,22).astype(float); a=a[(abs(a[:,6])<=45)&np.isfinite(a).all(1)]; d=pd.DataFrame(a,columns=COL+D7); d['id']+=i*1e6; L.append(d)
    d=pd.concat(L,ignore_index=True); d['t']=d.t.astype(int); d['pull']=-d['pull']; d['g']=GR[d.t]; d['ad']=ours.point(d,d.tm.values); d['mx']=1.23*d.bat+.2116*.92*d.v; d['hid']=pd.factorize(d.id)[0]; return d
O=read(*rec.split(',')); M=load('/root/b3-audit/ruled'); M=M[M.X&M.ev.notna()]; TR=pd.read_pickle('/root/w/mlbsw.pkl'); TR=TR[TR.X&TR.ev.notna()]; MP=pd.read_pickle('/root/w/p1.pkl')
def ev(O,q):
    y=O.ev.values.copy()
    if 'o' in q or 'x' in q:      # the off-center loss worked out again, not in a straight line: sq x off x (the collision's own loss)^lose
        a=np.maximum(O.ev.values-O.do.values,0)*10; Tt=y+NOW['o']*a; g=np.clip(a/Tt/O.sqr.values,0,1); y=Tt*(1-np.minimum(.95,O.sqr.values*q.get('o',NOW['o'])*g**(q.get('x',NOW['x'])/NOW['x'])))
    for c in STEP:
        if c in q and c not in 'ox': y=y+(O['d'+c].values-O.ev.values)*(q[c]-NOW[c])/STEP[c]
    return (y+(O.sq.values-O.ev.values)*(q.get('k',NOW['k'])-NOW['k'])*O.dbs.values/np.log(1.15))*np.exp(-(q.get('b',NOW['b'])-NOW['b'])*O.dbs.values)
SH=np.array([.5,.6,.7,.75,.8,.85,.9,.95,1.])
def pre(id_,b,n0=180): n=np.bincount(id_); m=np.bincount(id_,b)/np.maximum(n,1); ok=n>=n0; w=ok*1.; c=(w*m).sum()/w.sum(); u=np.where(ok,m-c,0); return id_,n,u/(u*u).sum()
def slope(P,y): id_,n,u=P; return (u*np.bincount(id_,y,len(n))/np.maximum(n,1)).sum()
def curve(P,x,h=.004): return np.array([100*slope(P,ndtr((s-x)/h)) for s in SH])
MP['hid']=pd.factorize(MP.u)[0]; Pm=pre(MP.hid.values,MP.b.values.astype(float)); mcv=curve(Pm,MP.x.values); mev=slope(Pm,MP.EV.values)
e=np.array([0,50,60,65,70,75,80,85,90,95,100,105,110,130.]); D_=[-91,-30,-20,-10,0,10,20,30,91]; cdf=lambda v:ndtr((v[:,None]-e[None,1:-1])/1.).mean(0); G=lambda O:[O.g.values==g for g in range(3)]; mc=[cdf(M.ev.values[M.g==g]) for g in range(3)]; mh=[100*(M.ev.values[M.g==g]>=95).mean() for g in range(3)]
db=lambda D:D.g.values*8+np.clip(np.digitize(D.ad,D_)-1,0,7); td=db(TR); mm=np.bincount(td,TR.ev,24)/np.bincount(td,minlength=24)
L_=[-91,-20,0,10,20,30,40,50,91]; U=np.array([90.,95,100,105]); M=M[M.la.notna()]; lb=lambda la:np.clip(np.digitize(la,L_)-1,0,7)
def over(k,y): n=np.bincount(k,minlength=8); return np.array([100*np.bincount(k,ndtr(y-u),8)/n for u in U])      # over 90, 95, 100, 105 mph by launch
mo=over(lb(M.la.values),M.ev.values); lo=lb(O.la.values); wl=np.sqrt(np.bincount(lo,minlength=8)/len(O))
def parts(O):
    P=pre(O.hid.values,O.bat.values*0+O.dbs.values); od=db(O); nd=np.bincount(od,minlength=24); return P,od,nd,np.sqrt(nd/len(O)),G(O)
EB=np.arange(61.25,117,2.5); lx=lambda la:(np.clip(la,0,59)//4).astype(int); dx=lambda p:np.clip((p+45)//15,0,5).astype(int)
_o=M.pull.notna()&(M.pull.abs()<=45); _k=(np.clip(np.round((M.ev[_o]-61.25)/2.5),0,22).astype(int).values,lx(M.la[_o].values),dx(M.pull[_o].values)); _n=np.zeros((23,15,6)); _h=_n.copy(); np.add.at(_n,_k,1); np.add.at(_h,_k,M.hr[_o].values*1.); _w=_h.sum(2)/np.maximum(_n.sum(2),1); HT=(_h+8*_w[:,:,None])/(_n+8)
def hr(O,y):
    "MLB's own homers a ball at this exit speed, launch and direction"
    t=np.clip((y-61.25)/2.5,0,21.999); i=t.astype(int); f=t-i; l,p=lx(O.la.values),dx(O['pull'].values); return HT[i,l,p]*(1-f)+HT[i+1,l,p]*f
HW=None   # homers a ball x1000 by that table to aim at: 1.065 x P2's (1.073 a team-game over 104 to 107 and 373 to 376; MLB 1.144)
Z0=parts(O)
KW=[float(v) for v in os.environ.get("KW","1.3,1,.6").split(",")]
HW=float(os.environ.get('HW',1.065))*1000*hr(O,O.ev.values).mean(); SQ=float(os.environ.get('SQ',1)); HS=float(os.environ.get('HS',0)); E4=np.arange(40,121,4.); h4=lambda v:100*np.diff(np.r_[0,ndtr((E4[1:-1,None]-v[None])/.7).mean(1),1]); m4=h4(M.ev.values)      # HW, SQ: aims for homers and for the squared-up slope, x MLB's; HS: weight of whole.py's own bins
def res(x):
    q=dict(zip(free,x)); y=ev(O,q); P,od,nd,wd,g=Z0; r=[100*(cdf(y[g[k]])-mc[k])*KW[k] for k in range(3)]+[((over(lo,y)-mo)*wl).ravel()]+[4*wd*(np.bincount(od,y,24)/np.maximum(nd,1)-mm)]
    return np.concatenate(r+[(curve(P,y/O.mx.values)-mcv*SQ)*np.array([1,1,3,3,5,3,3,3,3]),HS*(h4(y)-m4),[float(os.environ.get('WE',20))*(slope(P,y)-mev*float(os.environ.get('EVS',1))),2*(1000*hr(O,y).mean()-HW)],[.15*(q[c]-NOW[c])/PRI[c] for c in free]])
def tell(n,O,y,Z):
    P,od,nd,wd,g=Z; q=100*(y>=95); s=100*(y/O.mx.values>=.8); idn=np.bincount(O.hid); ok=idn>=180; sp=(np.bincount(O.hid,s)/np.maximum(idn,1))[ok]; hc=(np.bincount(O.hid,hr(O,y))/np.maximum(idn,1))[ok]
    print('%-7s'%n,'EV %.2f 95+ %.1f by kind %s 105+ %.1f | a mph: EV %+.2f squared up %+.2f 95+ %+.2f | under share'%(y.mean(),q.mean(),' '.join('%.1f'%q[k].mean() for k in g),100*(y>=105).mean(),slope(P,y),slope(P,s),slope(P,q)),' '.join('%+.2f'%v for v in curve(P,y/O.mx.values)),'| wrong %.1f |'%(.5*abs(h4(y)-m4).sum()),'squared up %.1f, spread %.1f | homers x1000 by the table %.2f, spread %.1f'%(s.mean(),sp.std(),1000*hr(O,y).mean(),1000*hc.std()))
    return y
F=lambda a:' '.join('%.1f'%v for v in a)
if __name__=='__main__':
    x0=np.array([NOW[c] for c in free]); print('MLB     EV %.2f 95+ %.1f by kind %s 105+ %.1f | a mph: EV %+.2f squared up %+.2f 95+ %+.2f | under share'%(M.ev.mean(),100*(M.ev>=95).mean(),' '.join('%.1f'%v for v in mh),100*(M.ev>=105).mean(),mev,slope(Pm,MP.sq.values),slope(Pm,MP.hh.values)),' '.join('%+.2f'%v for v in mcv),'| squared up %.1f'%MP.sq.mean())
    y0=tell('P2',O,ev(O,{}),Z0); f=least_squares(res,x0,x_scale=[PRI[c] for c in free],diff_step=1e-3 if 'k' not in free else None,max_nfev=25); q=dict(zip(free,f.x)); y=tell('arm',O,ev(O,q),Z0); print('  less MLB, 40 44 ..',F(h4(y)-m4)); print(free,'cost %.1f, was %.1f'%(f.cost,(res(x0)**2).sum()/2),{KEY[c]:round(float(v),5) for c,v in q.items()})
    for k in range(3): print('  ',GN[k],'under 50 60 65 .. 110: MLB',F(100-100*mc[k]),'| P2',F(100-100*cdf(y0[Z0[4][k]])),'| arm',F(100-100*cdf(y[Z0[4][k]]))); print('     mph by direction: MLB',F(mm[k*8:k*8+8]),'| P2',F(np.bincount(Z0[1],y0,24)[k*8:k*8+8]/np.maximum(Z0[2][k*8:k*8+8],1)),'| arm',F(np.bincount(Z0[1],y,24)[k*8:k*8+8]/np.maximum(Z0[2][k*8:k*8+8],1)))
    A=json.load(open(inp)); [A.__setitem__(KEY[c],round(float(v),5)) for c,v in q.items() if c!='e']
    if 'e' in q: A['SWING.along.end']=[round(float(q['e']),4),2.9868]
    json.dump(A,open(out,'w'))
