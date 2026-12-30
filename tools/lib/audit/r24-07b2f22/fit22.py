# 7b2f22 (691): his reach on paper: rec22.js's .r rows under each set against MLB's shares; then his misplay's two numbers on that set's balls.   python3 -I -W ignore fit22.py sets.json reach [show,..] | misplay INDEX ..
import os,sys,json; H=os.path.dirname(os.path.abspath(sys.argv[0])); sys.path.insert(0,H+'/../r24-07b2f19'); from lib19 import *
S=json.load(open(sys.argv[1])); n=5+5*len(S); P20=mlb(); P20=P20[P20.man>0]
R=[np.fromfile('/root/w/s22/t5-%d.f32.r'%s,'f4').reshape(-1,n).astype(float) for s in SEEDS]; Y=np.repeat(SEEDS,[len(r) for r in R]); R=np.concatenate(R); ev,la=R[:,0],R[:,1]
BN=['-50:-36','-65:-51','-66 up']; SN=['40','50','60','70-85']; DN=['<8','8-20','20+']; WH=((0,'P'),(1,'C'),(2,'1B'),(4,'3B'))
bnd=lambda l:np.where(l>-35.5,-1,np.digitize(-l,[50.5,65.5])); sp=lambda e:np.where((e<40)|(e>=85),-1,np.digitize(e,[50,60,70])); ang=lambda x,y:np.digitize(np.abs(np.degrees(np.arctan2(x,y))),[8,20])
def rate(h,k,y,ys):
    p=h[k].mean(); q=[h[k&(y==z)].mean() for z in ys]; return 100*p,100*max(np.sqrt(p*(1-p)/k.sum()),np.std(q,ddof=1)/np.sqrt(len(q))),' '.join('%.0f'%(100*z) for z in q)
mb,ms,md=bnd(P20.la.values),sp(P20.ev.values),ang(P20.x.values,P20.yy.values); my,mm=P20.y.values,P20.man.values-1; mc=((P20.la<-15)&(P20.ev<75)&(P20.man<7)).values
rb,rs=bnd(la),sp(ev); rc=(la<-15)&(ev<75)
W=lambda i:R[:,5+5*i]
CE=[('s',b,s) for b in (2,1,0) for s in range(4)]+[('d',d,0) for d in range(3)]
def cell(i,c,j=0):
    if c[0]=='s': return rate(mm==j,(mb==c[1])&(ms==c[2]),my,YRS),rate(W(i)==j,(rb==c[1])&(rs==c[2]),Y,SEEDS)
    return rate(mm==j,mc&(md==c[1]),my,YRS),rate(W(i)==j,rc&(W(i)>=0)&(ang(R[:,6+5*i],R[:,7+5*i])==c[1]),Y,SEEDS)
def score(i): return sum((o[0]-m[0])**2/(m[1]**2+o[1]**2+4) for m,o in (cell(i,c) for c in CE))
KI=(('soft chop',lambda e,l:(l<-15)&(e<75)),('hard chop',lambda e,l:(l<-15)&(e>=75)),('soft',lambda e,l:(l>=-15)&(e<85)),('hard',lambda e,l:(l>=-15)&(e>=85)))
if sys.argv[2]=='reach':
    hard=KI[3][1](ev,la); h0=((W(0)==0)&hard).sum(); T=sorted((score(i),i) for i in range(len(S)))
    print('score over %d cells; his hard balls against today\'s'%len(CE)); print(' | '.join('%s %.0f %+.0f%%'%(json.dumps(S[i]).replace('"',''),x,100*(((W(i)==0)&hard).sum()/h0-1)) for x,i in T))
    B=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else [0]+[next(i for x,i in T if S[i] and len(S[i])==k) for k in (1,2)]
    print('shown: '+' || '.join(json.dumps(S[i]) for i in B))
    for c in CE:
        m=cell(0,c)[0]; print(' %-13s MLB %.0f (%s; %.1f) | '%((BN[c[1]]+' '+SN[c[2]]) if c[0]=='s' else 'soft chop '+DN[c[1]],m[0],m[2],m[1])+' | '.join('%.0f'%cell(i,c)[1][0] for i in B))
    print(' others, -65:-51 at 40 50 60: '+'; '.join(nm+' MLB '+' '.join('%.0f'%cell(0,('s',1,s),j)[0][0] for s in range(3))+' | '+' | '.join(' '.join('%.0f'%cell(i,('s',1,s),j)[1][0] for s in range(3)) for i in B) for j,nm in WH[1:]))
    print(' of 1,000 by kind, P: '+'; '.join(k+' MLB %.1f | '%(1000*((mm==0)&g(P20.ev,P20.la)).mean())+' '.join('%.1f'%(1000*((W(i)==0)&g(ev,la)).mean()) for i in B) for k,g in KI))
    for b in (2,1): print(' his feet, %s, median 40 50 60: '%BN[b]+' | '.join(' '.join('%.0f'%np.median(np.hypot(R[:,6+5*i],R[:,7+5*i])[(rb==b)&(rs==s)&(W(i)>=0)]) for s in range(3)) for i in B))
else:
    from scipy.optimize import least_squares
    U=(np.arange(40)+.5)/40; f=lambda m:1/(1+np.exp(np.clip(m/.07,-50,50))); M=pd.read_pickle('/root/w/mlb20.pkl'); M=M[M.man==1]; he=(M.hit|M.err).values
    TG=[rate(he,g(M.ev,M.la).values,M.y.values,YRS) for _,g in KI]
    for i in map(int,sys.argv[3:]):
        k=W(i)==0; m,t,hd,e,l=R[k,9+5*i],R[k,8+5*i],R[k,4],ev[k],la[k]; cl=f(m); lo=np.mean([f(m+2.1*np.log(1-u)) for u in U],axis=0); G=[g(e,l) for _,g in KI]
        row=lambda p:np.array([100*(cl+np.minimum(.9,p*hd)*(lo-cl))[g].mean() for g in G]); old=row(np.where(e<60,.126,.868*np.exp(.0327*(e-90)))); er=np.array([np.hypot(x[1],100*np.sqrt(.2*.8/g.sum())) for x,g in zip(TG,G)])
        r=min((least_squares(lambda q:(row(np.exp(q[0]-q[1]*t))-[x[0] for x in TG])/er,q0) for q0 in ([0,1],[1,2],[-1,.3])),key=lambda z:z.cost); a,b=np.exp(r.x[0]),r.x[1]; z=row(a*np.exp(-b*t))
        print(json.dumps(S[i]),'at %.3f fall %.3f, left %.1f'%(a,b,2*r.cost)); [print('  %-9s n %d MLB %.1f (%s; %.1f) old numbers %.1f fitted %.1f | clean %.1f, always %.1f | his seconds 10 50 90 '%(KI[j][0],G[j].sum(),TG[j][0],TG[j][2],TG[j][1],old[j],z[j],100*cl[G[j]].mean(),100*lo[G[j]].mean()),np.round(np.percentile(t[G[j]],[10,50,90]),2)) for j in range(4)]
