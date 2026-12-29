# 7b2f12 (666), part 2: the three ways a low ball ends (an out or error in the infield; an infield hit; through), by feet from the nearest man's usual spot inside exit speed; MLB, ours on its mix, the door's balls apart. Counts only.   python3 -I -W ignore ways12.py ARM [PAPER]
import sys; ARM=sys.argv[1]; src=open('../r24-07b2f11/by11.py').read().split("if A[0]=='BANDS'")[0]; sys.argv=['x','NONE',ARM]; exec(src)
F6=[0,3,6,10,15,20,999]; FN=['0-3','3-6','6-10','10-15','15-20','20+']; EB=[0,75,85,95,105,200]; EN=['<75','75-85','85-95','95-105','105+']; NP=['first','second','third','short']; DR=(1,2,3); NB_=60
def kinds(arm):   # rec666's rows, kept as ours() keeps them
    L=[]
    for q in SEEDS: a=np.fromfile('/root/w/s651/%s-%d.f32'%(arm,q),'f4').reshape(-1,102); k=np.fromfile('/root/w/s651/%s-%d.f32.kind'%(arm,q),'f4').reshape(-1,12); p=np.fromfile('/root/w/s651/%s-%d.f32.past'%(arm,q),'u1'); assert len(a)==len(k)==len(p); s=(a[:,1].astype(float)<9.5)&(a[:,5]!=-1)&(a[:,5]!=-3)&(a[:,23]==0); L.append(np.c_[k,p][s])
    return np.concatenate(L).astype(float)
def load(arm):
    U=usual(None,True); MM=[]
    for s in DR: m=mine(s); m['f'],m['near']=aside_(m,U); MM.append(m)
    OO=[]; U=None
    for s in DR: z=oursat(arm,s+9); U=usual(z,False) if U is None else U; z['f'],z['near']=aside_(z,U); OO.append(z)
    return MM,OO
def box(z): return np.digitize(z.ev,EB[1:-1])*6+np.digitize(z.f,F6[1:-1])
def mix(z): return ((z.L.astype(int)*2+state(z.bases)).values*9+np.digitize(z.ev,[70,75,80,85,90,95,100,105]))*4+np.digitize(z.la,[-5,1.5,6.5])
NK=144
def table(m,bm,o,bo,Ym,Yo,nb,wm=None,wo=None):   # MLB's shares in each box, ours on MLB's mix inside it, the boxes' share of the balls
    wm=np.ones(len(m[0])) if wm is None else wm; wo=np.ones(len(o)) if wo is None else wo
    km,ko=bm*NK+m[1],bo*NK+o; N=nb*NK; cm=np.bincount(km,wm,N); co=np.bincount(ko,wo,N); g=co>0; t=np.bincount(bm,wm,nb); A=np.stack([np.bincount(bm,wm*y,nb)/np.maximum(t,1e-9) for y in Ym],1)
    w=(cm*g).reshape(nb,NK); B=np.stack([((w*(np.bincount(ko,wo*y,N)/np.maximum(co,1e-9)).reshape(nb,NK)).sum(1)/np.maximum(w.sum(1),1e-9)) for y in Yo],1); return A,B,t/t.sum()
def ym(m): t=m.thru.values; h=(m.hit.values>0)&~t; e=(m.err.values>0)&~t; return [~t&~h,h,t,e]
def yo(o,K): t=o.thru.values; h=o.hit.values&~t; e=o.err.values&~t; d=(K[:,0]==4)&o.who.between(2,5).values&(o.caught.values==0)&h; return [~t&~h,h,t,e,d]
if __name__=='__main__' and 'NOPRINT' not in globals():
    MM,OO=load(ARM); K=kinds(ARM); np.save('/root/w/k_%s.npy'%ARM,K); R=np.random.default_rng(5); GA=pd.factorize(MM[0].game_pk)[0]; WM=[R.poisson(1,GA.max()+1)[GA].astype(float) for _ in range(NB_)]; WO=[R.poisson(1,len(K)).astype(float) for _ in range(NB_)]
    PM,PO=[(np.zeros(len(m)),mix(m)) for m in MM],[mix(o) for o in OO]; YM,YO=ym(MM[0]),yo(OO[0],K); hot=K[:,12]>0
    def run(bm,bo,nb,sel=None,boot=True):
        f=lambda i,wm=None,wo=None:table(PM[i],bm[i],PO[i],bo[i],YM,YO,nb,wm,wo); s0=None if sel is None else sel*1.; r=[f(i,s0) for i in range(3)]; a,b,s=[np.mean([x[k] for x in r],0) for k in range(3)]
        if not boot: return a,b,s
        q=[f(0,WM[j]*(1 if s0 is None else s0),WO[j]) for j in range(NB_)]; ea=np.std([x[0] for x in q],0); eb=np.std([x[1] for x in q],0); G=np.std([1000*x[2][:,None]*(x[1][:,:4]-x[0]) for x in q],0); cum=np.std([(1000*x[2][:,None]*(x[1][:,:4]-x[0])).reshape(-1,6,4).sum(0) if nb==30 else np.zeros((6,4)) for x in q],0); cs=np.std([(1000*x[2][:,None]*(x[1][:,:4]-x[0])).reshape(-1,6,4).sum(1) if nb==30 else np.zeros((5,4)) for x in q],0); al=np.std([(1000*x[2][:,None]*(x[1][:,:4]-x[0])).sum(0) for x in q],0); return a,b,s,ea,eb,G,cum,cs,al
    bm,bo=[box(m) for m in MM],[box(o) for o in OO]; a,b,s,ea,eb,G,cum,cs,al=run(bm,bo,30); D=1000*s[:,None]*(b[:,:4]-a)
    print('%s: MLB %d low balls, ours %d. door: %.1f of 1,000 of ours as they fall; of them a man had been got by first %.1f; not hits: kind 4 an infielder had, no hit %.2f'%(ARM,len(MM[0]),len(K),1000*YO[4].mean(),1000*(YO[4]&hot).mean(),1000*((K[:,0]==4)&OO[0].who.between(2,5).values&~OO[0].hit.values).mean()))
    print('1. of 100 in the box: out or error; infield hit; through | MLB (errors), ours (errors) with the door inside the hits, [the door]')
    for e in range(5):
        for k in range(6): i=e*6+k; print('  %-6s %-5s %5.1f of 1,000 | MLB %5.1f %5.1f %5.1f (%.1f %.1f %.1f) | ours %5.1f %5.1f %5.1f (%.1f %.1f %.1f) [%.1f] | err MLB %.1f ours %.1f'%(EN[e],FN[k],1000*s[i],*100*a[i,:3],*100*ea[i,:3],*100*b[i,:3],*100*eb[i,:3],100*b[i,4],100*a[i,3],100*b[i,3]))
    S=lambda X,ax:(1000*s[:,None]*X).reshape(5,6,-1).sum(ax); 
    for nme,ax,N,E_ in (('feet',0,FN,cum),('speed',1,EN,cs)):
        print('2. of 1,000 low balls, by %s: balls | MLB out hit through | ours out, ordinary hit, door, through | ours less MLB out, hit in all, through (error) | less MLB, hits without the door | errors MLB, ours'%nme); x,y=S(a,ax),S(b,ax); t=(1000*s).reshape(5,6).sum(ax)
        for i,n in enumerate(N): print('  %-6s %6.1f | %6.1f %5.1f %6.1f | %6.1f %5.1f %5.1f %6.1f | %+5.1f (%.1f) %+5.1f (%.1f) %+5.1f (%.1f) | %+5.1f | %.1f %.1f'%(n,t[i],*x[i,:3],y[i,0],y[i,1]-y[i,4],y[i,4],y[i,2],y[i,0]-x[i,0],E_[i,0],y[i,1]-x[i,1],E_[i,1],y[i,2]-x[i,2],E_[i,2],y[i,1]-y[i,4]-x[i,1],x[i,3],y[i,3]))
    x,y=S(a,0).sum(0),S(b,0).sum(0); print('  all    %6.1f | %6.1f %5.1f %6.1f | %6.1f %5.1f %5.1f %6.1f | %+5.1f (%.1f) %+5.1f (%.1f) %+5.1f (%.1f) | %+5.1f | %.1f %.1f'%(1000,*x[:3],y[0],y[1]-y[4],y[4],y[2],y[0]-x[0],al[0],y[1]-x[1],al[1],y[2]-x[2],al[2],y[1]-y[4]-x[1],x[3],y[3]))
    print('3. infield hits of 100 balls an infielder, the pitcher or the catcher ended with: MLB; ours in all; ours without the door\'s balls')
    for e in range(5): print('  %-6s '%EN[e]+' | '.join('%4.1f; %4.1f; %4.1f'%(100*a[i,1]/(a[i,0]+a[i,1]),100*b[i,1]/(b[i,0]+b[i,1]),100*(b[i,1]-b[i,4])/(b[i,0]+b[i,1]-b[i,4])) for i in range(e*6,e*6+6)))
    print('  all    '+' | '.join('%4.1f; %4.1f; %4.1f'%(100*X[1]/(X[0]+X[1]),100*Y[1]/(Y[0]+Y[1]),100*(Y[1]-Y[4])/(Y[0]+Y[1]-Y[4])) for X,Y in zip(S(a,0),S(b,0))))
    print('4. by year 2024 2025 2026, ours less MLB of 1,000 low balls, by feet: out; hit without the door; through'); 
    yr=[run(bm,bo,30,MM[0].y.values==y,False) for y in (2024,2025,2026)]
    for k in range(6): print('  %-6s '%FN[k]+' ; '.join(' '.join('%+5.1f'%((1000*s_[:,None]*(b_[:,c:c+1]-(b_[:,4:5] if c==1 else 0)-a_[:,c:c+1])).reshape(5,6).sum(0)[k]) for a_,b_,s_ in yr) for c in (0,1,2)))
    print('  MLB infield hits of 100 in the band, by year: '+' | '.join('%s %s'%(EN[e],' '.join('%.1f'%(100*(s_[:,None]*a_).reshape(5,6,-1).sum(1)[e,1]/s_.reshape(5,6).sum(1)[e]) for a_,_,s_ in yr)) for e in range(5)))
    print('5. by the nearest man and feet (0-6, 6-15, 15+), of 1,000 low balls: balls | MLB out hit through | ours out, ordinary hit, door, through | less MLB out, hit without door, through (error)')
    c=lambda z:z.near.values.astype(int)*3+np.digitize(z.f,[6,15]); a,b,s,ea,eb,G,*_=run([c(m) for m in MM],[c(o) for o in OO],12)
    for i in range(12): w=1000*s[i]; print('  %-6s %-5s %6.1f | %6.1f %5.1f %5.1f | %6.1f %5.1f %5.1f %5.1f | %+5.1f (%.1f) %+5.1f (%.1f) %+5.1f (%.1f)'%(NP[i//3],('0-6','6-15','15+')[i%3],w,*w*a[i,:3],w*b[i,0],w*(b[i,1]-b[i,4]),w*b[i,4],w*b[i,2],w*(b[i,0]-a[i,0]),G[i,0],w*(b[i,1]-b[i,4]-a[i,1]),G[i,1],w*(b[i,2]-a[i,2]),G[i,2]))
