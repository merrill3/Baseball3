# 7b2f (543): shared parts: MLB's low balls at their true places (prep43.py), the same balls through our field (toss43.js), our seasons (rec43.js), Savant's infield plays; every place read by low.py's rule on the same cells.   from lib43 import *
import os,sys,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2a2'); from lib72 import *
OC='i code who t x yy sp r sx sy ft s ix iy m foul dive air tb _ x3 y3 x4 y4 x5 y5 x6 y6'.split(); D=D6; F=np.arange(-27.5,28,5.); PN={1:'P',2:'C',3:'1B',4:'2B',5:'3B',6:'SS'}; MPH=((90,98),(98,130)); LN=(-25,-10,-3,0,2,4,6,8)
s4=lambda v,k='%4.0f':' '.join(k%x if x==x else '   .' for x in v)
def real(y=(2024,2025)): d=pd.read_pickle('/root/w/q.pkl'); d=d[d.y.isin(y)].copy(); d['thru']=d.pos>=7; return d
def grid(d,seed=5):   # who has it, and where, read as low.py reads MLB's: infielders on the 15 ft cells spread over themselves, the rest as they are
    r=np.random.default_rng(seed); X,Y=[G(d[c])+r.uniform(-7.5,7.5,len(d)) for c,G in (('x',GX),('yy',GY))]; return np.where(d.pos.between(3,6),np.degrees(np.arctan2(X,Y)),np.degrees(np.arctan2(d.x,d.yy)))
def toss(n,y=(2024,2025)):
    q=pd.read_pickle('/root/w/q.pkl'); o=pd.DataFrame(np.fromfile('/root/w/t/%s.f32'%n,'f4').reshape(-1,28).astype('f8'),columns=OC); j=o.i.astype(int).values; 
    for c in 'y R ev la b ab batter'.split(): o[c]=q[c].values[j]
    o['q0']=q.q.values[j]; o=o[(o.foul==0)&o.y.isin(y)].copy(); o['pos']=o.who+1; o['hit']=(o.tb>0)*1; o['err']=(o.code==7)*1; o['out']=(o.hit==0)&(o.err==0); o['thru']=o.pos>=7; o['q']=grid(o); return o
def season(n,S,mtl=False):   # our seasons' low balls; /root/w/r2/NAME-SEED
    a=ours(*['/root/w/r2/%s-%s'%(n,s) for s in S],mtl=mtl); a['err']=(a.code==7)*1; a['hit']=((a.hit>0)&(a.err==0))*1; a['out']=(a.hit==0)&(a.err==0); a['thru']=a.pos>=7; return a
AC='r sx sy ix iy b x3 y3 x4 y4 x5 y5 x6 y6'.split()
def season43(n,S,mtl=False):   # the same with who was asked and where they stood (rec43.js)
    M=json.load(open('/root/w/parks.json'))['id'].index('MTL'); r=[]
    for s in S:
        f='/root/w/r2/%s-%s'%(n,s); d=season(n,(s,),mtl); k=pd.DataFrame(np.fromfile(f+'.fly','f4').reshape(-1,24)[:,[1,10,12]].astype('f8'),columns=['la','park','foul']); a=pd.DataFrame(np.fromfile(f+'.ask','f4').reshape(-1,14).astype('f8'),columns=AC); assert len(a)==len(k); a=a[((k.foul==0)&(k.la<10)&((k.park!=M)|mtl)).values]; assert len(a)==len(d),(len(a),len(d)); 
        for c in AC: d[c]=a[c].values
        d['seed']=s; r.append(d)
    return pd.concat(r,ignore_index=True)
B6=lambda v:np.clip(((np.asarray(v)+48)//6).astype(int),0,15)
def by(d,c='thru',w=None): g=d.groupby(B6(d.q))[c]; return (100.*g.mean()).reindex(range(16)),g.size().reindex(range(16)).fillna(0)
def through(m,o): # per side: MLB of 100, ours, gap, enough balls
    r={}
    for R in (True,False): a,n=by(S(m,R)); b,k=by(S(o,R)); r[R]=(a,b,b-a,n)
    return r
def sav(y=(2024,2025)): a=pd.read_pickle('/root/w/oaa.pkl'); a=a[a.y.isin(y)&(a.way!='Back')].copy(); X=[a.sx+7,a.sy-6.5,a.ix+7,a.iy-6.5]; a['R']=a.side=='R'; a['out']=a.out==1; return feet(a,X)
_c=None
ck=lambda R,p,e:(np.asarray(R).astype(int)*64+np.asarray(e>=90).astype(int)*32+np.clip((np.asarray(p)+48)//3,0,31).astype(int))
def charge():   # Savant's own choice of whom to charge with a hit past the infield: shares by batter's side, 3 degrees of direction and speed (under 90, 90 up)
    global _c
    if _c is None:
        A=sav(); A=A[(A.hit==1)&(A.pd>110)]; k=ck(A.R,A.dp,A.ev); t=np.zeros((128,4))+1e-6; np.add.at(t,(k,A.pos.astype(int).values-3),1.); _c=np.cumsum(t/t.sum(1,keepdims=True),1)
    return _c
def asked(o,own=False):   # whose ball it was: whoever had it; one that got past, charged as Savant charges them (own=True: to whoever came nearest, 539's way)
    a=o[(o.la<10)&(o.r>=2)&(o.r<=5)].copy(); a['pos']=a.r+1; X=[GX(a.sx),GY(a.sy),GX(a.ix),GY(a.iy)]
    if own or 'x3' not in a: return feet(a,X)
    t=a.thru.values; r=np.random.default_rng(6); C=charge(); g=np.degrees(np.arctan2(a.ix,a.iy)).values; u=r.random(len(a)); P=3+(u[:,None]>C[ck(a.R,g,a.ev)]).sum(1).clip(0,3); P=np.where(t,P,a.pos).astype(int); a['pos']=P
    s=a[['x3','y3','x4','y4','x5','y5','x6','y6']].values; j=np.arange(len(a)); sx,sy=s[j,2*(P-3)],s[j,2*(P-3)+1]; d=np.hypot(sx,sy); ix=np.where(t,d*np.sin(np.radians(g)),a.ix); iy=np.where(t,d*np.cos(np.radians(g)),a.iy); return feet(a,[GX(sx),GY(sy),GX(ix),GY(iy)])
def feet(a,X): q=np.random.default_rng(5); X=[np.asarray(v,float)+q.uniform(-7.5,7.5,len(a)) for v in X]; a['ds']=np.degrees(np.arctan2(X[0],X[1])); a['dp']=np.degrees(np.arctan2(X[2],X[3])); a['feet']=np.hypot(X[0],X[1])*np.sin(np.radians(a.dp-a.ds)); a['deep']=np.hypot(X[0],X[1]); a['pd']=np.hypot(X[2],X[3]); return a
def reach(d,p,e): d=d[(d.pos==p)&(d.ev>=e[0])&(d.ev<e[1])]; g=d.groupby(pd.cut(d.feet,F,labels=False)).out; return (100.*g.mean()).reindex(range(11)),g.size().reindex(range(11)).fillna(0)
def hits(d): return [100*d.hit[d.la.between(a-.5,a+.5) if a>-25 else d.la.between(-25,-20)].mean() for a in LN]
def who(d): x=d[d.out]; return [1000*(x.pos==c).sum()/len(d) for c in (1,3,4,5,6)]
def score(n,o,m=None,A=None,full=True,f=print,ask=True):
    m=real() if m is None else m; A=sav() if A is None else A; T_=through(m,o); f('== %s | outs of 100 %.1f (MLB %.1f) hits %.1f (%.1f) infield hits of 1,000 %.0f (%.0f) errors %.1f (%.1f) | outs by P 1B 2B 3B SS %s (%s)'%(n,100*o.out.mean(),100*m.out.mean(),100*o.hit.mean(),100*m.hit.mean(),1000*((o.hit>0)&~o.thru).mean(),1000*((m.hit>0)&~m.thru).mean(),1000*o.err.mean(),1000*m.err.mean(),s4(who(o)),s4(who(m))))
    for R in (True,False):
        a,b,g,k=T_[R]; ok=k>=300; f('  %s through of 1,000 %.0f (%.0f)  gap %s | past 6: %d, worst %.0f'%('RL'[not R],1000*S(o,R).thru.mean(),1000*S(m,R).thru.mean(),s4(g,'%+4.0f'),(g[ok].abs()>6).sum(),g[ok].abs().max()))
    f('  hits by launch '+' '.join('%+.1f'%(a-b) for a,b in zip(hits(o),hits(m))))
    if ask:
        O=asked(o)
        for p in (5,6,4,3):
            for e in MPH: a,_=reach(A,p,e); b,k=reach(O,p,e); f('  %s %d+ MLB %s | ours less MLB %s | past 8: %d'%(PN[p],e[0],s4(a),s4(b-a,'%+4.0f'),((b-a).abs()>8).sum()))
