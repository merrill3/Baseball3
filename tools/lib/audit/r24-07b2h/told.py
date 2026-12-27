# 7b2h part 1.7: what a flight would do to our own played balls (arm i, 104 to 107): the rule's turn table fitted again on it, the starts moved by it, the same draws. Every row of Part 3 beside MLB.   python3 told.py NAME..  (base; fits)
from lib7h import *; TT=ARM['SWING.steer']['turn']; P5=np.arange(-50,51,5.)
def table_of(q):   # turn7.js's reading and turnfit7.py's shape; at and W kept
    out=[]
    for la in TT['la']:
        ev=90. if la<8 else 93. if la<40 else 85.; aa=6.5 if la<10 else 8.5 if la<25 else 10.6; o=fly(ev,np.full(21,float(la)),P5,aa,q); 
        if la<10: o=fly(ev,np.full(21,float(la)),P5,aa,q,ex=np.clip(130-o[:,R_],0,130))
        v=(P5-TT['at'])/TT['W']; h=v/np.sqrt(1+v*v); z=o[:,DP]-P5; out.append((z@h)/(h@h))
    return np.array(out)
BASE=table_of(Q0)
def tab(q): return np.array(TT['by'])*table_of(q)/BASE   # by its change, so the base's own table stays the base's
def turned(s,la,by): v=(s-TT['at'])/TT['W']; return s+np.interp(la,TT['la'],by)*v/np.sqrt(1+v*v)
def start(p,la,by):
    s=p.copy(); T=np.interp(la,TT['la'],by)
    for _ in range(12): v=(s-TT['at'])/TT['W']; h=np.sqrt(1+v*v); s-=(s+T*v/h-p)/(1+T/(TT['W']*h**3))
    return s
FC='ev la sp pull L aa spinZ cutZ dragZ airZ park hit foul p hr hrh r pd t wall wallh fair half _'.split()
def load(seeds=(104,105,106,107)):
    L=[]
    for s in seeds:
        d=pd.DataFrame(np.fromfile('/root/w/rec/i-%d.fly'%s,'f4').reshape(-1,24).astype('f8'),columns=FC); w=np.fromfile('/root/w/rec/i-%d.who'%s,'f4').reshape(-1,8)[:len(d)]; d=d[:len(w)].copy(); d['wx'],d['wy']=w[:,2],w[:,3]; L.append(d)
    d=pd.concat(L,ignore_index=True); d['aa']=d.aa.fillna(9.); d['R']=d.L==0; return d[d.park!=PK['id'].index('MTL')].reset_index(drop=True)
def meant(d,air=None):   # where the rule means each ball to land; with a new air map, where the same bat would now send it
    P=turned(d.pull.values,d.la.values,np.array(TT['by']))
    if air is None: return P
    from rule import K_,back,F0,C; K,l=K_(d,np.array(C['air'],float)); y=back(K,P-l)[0]; K=K_(d,np.array(air))[0]; j=np.clip((K<=y[:,None]).sum(1)-1,0,9); i=np.arange(len(y)); p=F0[j]+(y-K[i,j])/(K[i,j+1]-K[i,j])*9; return np.where(y<K[:,0],F0[0]+y-K[:,0],np.where(y>K[:,-1],F0[-1]+y-K[:,-1],p))+l
def replay(d,q,air=None):   # each ball flown on q from the start the rule would give it
    by=tab(q); s=d.pull.values if q is Q0 and air is None else start(meant(d,air),d.la.values,by); o=fly(d.ev,d.la,s,d.aa,q,d[['spinZ','cutZ','dragZ','airZ']].values,AIR[d.park.astype(int)],park=d.park,left=d.L); return o
D6=[-60,-30,-15,0,15,30,60]; L6=[15,20,25,30,35,40,50]
def hist(p): return np.histogram(np.clip(p,-44.99,44.99),np.arange(-45,46,15.))[0]
def tv(a,b): return 50*np.abs(a/a.sum()-b/b.sum()).sum()
def main():
    d=load(); d=d[d.la>=9.5].reset_index(drop=True); m=mlb((2024,2025)); full=mlb((2024,2025),10,90,0,den=True); hm=full.hit==4; O0=None
    hard=lambda la,ev:(ev>=98)&(la>=18)&(la<36)
    def rows(p,la,ev,hr): z=(ev>=98)&(la>=20)&(la<40); y=(ev>=98)&(ev<107)&(la>=15)&(la<50); return [100*hr[z&(p>=a)&(p<b)].mean() for a,b in zip(D6,D6[1:])],[100*np.mean([hr[y&(la>=a)&(la<b)&(ev>=e)&(ev<f)].mean() for e,f in ((98,101),(101,104),(104,107))]) for a,b in zip(L6,L6[1:])]
    M=rows(full.p.values,full.la0.values,full.ev.values,hm.values); print('MLB homers of 100, six directions',T3(M[0],1),'| by launch',T3(M[1],1),'| past 30 the other way %.1f'%(100*(full.p[hard(full.la0,full.ev)]<-30).mean()))
    for n in sys.argv[1:]:
        air=json.load(open('/root/w/air.json')) if n.endswith('+air') else None; b_=n.replace('+air',''); q=Q0 if b_=='base' else dict(Q0,**json.load(open('/root/w/fit/%s.json'%b_))); o=replay(d,q,air); fair=np.abs(o[:,DIR])<=45; hr=o[:,CLEAR]>0; fair|=hr; p=o[:,DIR]
        if O0 is None: O0=(o,fair,hr); was=(d.foul==0)
        print('\n## '+n,'| the rule\'s turn table by',T3(tab(q),2)); f=fair; la0=np.round(d.la.values)
        # the reading: caught at the glove, a single where it was picked up (moved with its ball)
        out,sgl=(d.hit==0).values,(d.hit==1).values; r,pp=read(o,out,np.zeros(len(d),bool)); pick=np.degrees(np.arctan2(d.wx,d.wy))*np.where(d.L>0,1,-1); mv=pick+(p-O0[0][:,DIR]); pp=np.where(sgl&np.isfinite(mv),mv,pp)
        x=pd.DataFrame(dict(p=pp,D=r-ref(d.ev,la0),la0=la0,ev=d.ev,R=d.R,park=d.park)); k=f&(x.ev>=88)&x.la0.between(10,40)&~x.park.isin(OUT_)&np.isfinite(x.D); x=x[k]; line=[]
        for j in range(3):
            for R in (None,True,False):
                g=lambda t:(t.ev>=EB[j])&(t.ev<EB[j+1])&((t.R==R) if R is not None else True); X,A=table(x,mask=g(x)),table(m,mask=g(m)); N=np.minimum(X[:,:,4],A[:,:,4]); a,w=off(shape(X[:,:,3]),shape(A[:,:,3]),N); b,_=off(shape(X[:,:,1]),shape(A[:,:,1]),N); line.append('%.1f/%.1f(%.0f)'%(a,b,w))
                if R is None: W=lambda T:np.nansum((T[:,:,2]-T[:,:,0])*A[:,:,4]*np.isfinite(X[:,:,2]),1)/(A[:,:,4]*np.isfinite(X[:,:,2])).sum(1); line.append('center'+T3(X[:,4,3]-A[:,4,3],1)+' spread'+T3(W(X))+' MLB'+T3(W(A))+' |')
        print('shape off, mean/middle(worst), all R L:'); [print('   %s:'%['88 to 95','95 to 101','101 up'][i//4],' '.join(line[i:i+4])) for i in (0,4,8)]
        P_=meant(d,air); print('meant fair of 100 above 10 degrees %.2f'%(100*(np.abs(P_)<=45).mean()),end=' | '); print('fair of 100 above 10 degrees %.2f | six landing steps, wrong place %.2f (as landed) | hard flies past 30 the other way %.1f'%(100*f.mean(),tv(hist(p[f]),hist(full.p.values)),100*(p[f&hard(d.la.values,d.ev.values)]<-30).mean()))
        print('exit speed of fair balls above 10 degrees, 10th 50th 90th',T3(np.quantile(d.ev[f],[.1,.5,.9]),1),'| 98 up of 100',T3([100*(d.ev[f]>=98).mean()],2)); H=rows(p[f],d.la.values[f],d.ev.values[f],hr[f]*1.); print('homers of 100, six directions',T3(H[0],1),'| by launch less MLB',T3(np.array(H[1])-M[1],1),'| homers against the base x %.3f'%(hr.sum()/O0[2].sum()),'| opposite, center, pull third x',T3([(hr&(p>=a)&(p<a+30)).sum()/max(1,(O0[2]&(O0[0][:,DIR]>=a)&(O0[0][:,DIR]<a+30)).sum()) for a in (-45,-15,15)],3))
        # hits: our own played hit, double and triple shares by carry, time up, direction and (for liners) speed; read at the new place
        key=lambda o:(np.clip(o[:,R_]//15,0,30)*100000+np.clip(o[:,T_]//.25,0,40)*1000+np.clip((o[:,DIR]+45)//7.5,0,11)).astype(int); a=(was&O0[1]&~O0[2]&(d.hit<4)).values; kk=key(O0[0]); G=pd.DataFrame(dict(k=kk[a],h=d.hit.values[a])); S=pd.DataFrame({c:(G.h==i)*1. for i,c in ((1,'s'),(2,'d'),(3,'t'))}).groupby(G.k).agg(['mean','size']); S=S[S[('s','size')]>=8]
        kn=key(o); L=(d.la.values<20); vals={}
        for c,w in (('s',.47),('d',.77),('t',1.07)): v=S[(c,'mean')]; b0,b1=pd.Series(kk).map(v).values,pd.Series(kn).map(v).values; use=np.isfinite(b0)&np.isfinite(b1)&f&O0[1]&~hr&~O0[2]; vals[c]=(b1-b0,use)
        th=lambda c,m_:1000*vals[c][0][vals[c][1]&m_].mean(); pb=O0[0][:,DIR]; alls=np.ones(len(d),bool); any_=lambda m_:th('s',m_)+th('d',m_)+th('t',m_)
        print('told, of 1,000 fair balls above 10 degrees: hits %+.1f doubles %+.1f triples %+.1f | liners (10 to 20): hits by opposite, center, pull third'%(any_(alls),th('d',alls),th('t',alls)),T3([any_(L&(pb>=a)&(pb<a+30)) for a in (-45,-15,15)],1))
if __name__=='__main__': main()
