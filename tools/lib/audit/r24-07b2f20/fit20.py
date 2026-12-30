# 7b2f20 (688): the push on paper: rec20.js's .s rows under each set against MLB's pick-up feet.   python3 -I -W ignore fit20.py sets.json [ARM] [top]
import os,sys,json; H=os.path.dirname(os.path.abspath(sys.argv[0])); sys.path.insert(0,H+'/../r24-07b2f19'); from lib19 import *
S=json.load(open(sys.argv[1])); A=(sys.argv[2:3] or ['t3e'])[0]; top=int((sys.argv[3:4] or [6])[0]); n=4+5*len(S)
R=[np.fromfile('/root/w/s20/%s-%d.f32.s'%(A,s),'f4').reshape(-1,n).astype(float) for s in SEEDS]; Y=np.repeat(range(4),[len(r) for r in R]); R=np.concatenate(R)
M=mlb(); M=M[(M.ev<70)&(M.la<=-36)]; M=M.assign(r=np.hypot(M.x,M.yy)); M=M[(M.man>0)&M.r.notna()]
band=lambda la:np.digitize(-la,[50.5,65.5]); sp=lambda ev:np.digitize(ev,[40,50,60]); BN=['-50:-36','-65:-51','-66 up']; SN=['<40','40','50','60']; Q=[10,50,90]
M['b']=band(M.la);M['s']=sp(M.ev); rb,rs=band(R[:,1]),sp(R[:,0]); rng=np.random.default_rng(1)
def boot(v): 
    v=np.asarray(v); return np.std([np.percentile(rng.choice(v,len(v)),Q) for _ in range(60)],axis=0)
C={}
for b in range(3):
    for s in range(4):
        m=M[(M.b==b)&(M.s==s)]; k=(rb==b)&(rs==s)
        if len(m)>=30 and k.sum()>=30: C[b,s]=(np.percentile(m.r,Q),boot(m.r),k,boot(R[k,5]),len(m),' '.join('%.0f'%m.r[m.y==y].median() for y in YRS))
def score(i,one=0):
    o=0
    for (b,s),(q,e,k,f,_,_) in C.items(): o+=(((np.percentile(R[k,4+5*i+1],Q)-q)**2)/(e**2+f**2+9)).sum()
    return o
T=[(score(i),i) for i in range(len(S))]
if __name__=='__main__':
    print('score, %d cells x 3; as it is %.0f, no push %.0f'%(len(C),T[0][0],T[1][0]))
    for nm in (1,2):
        print(' %d number%s: '%(nm,'s'*(nm>1))+' | '.join('%s %.0f'%(json.dumps(S[i]).replace('"',''),x) for x,i in sorted(t for t in T if S[t[1]] and len(S[t[1]])==nm)[:top]))
    b1=min(t for t in T if S[t[1]] and len(S[t[1]])==1)[1]; B=[0,1,b1]+([min(t for t in T if S[t[1]] and len(S[t[1]])==2)[1]] if any(S[i] and len(S[i])==2 for i in range(len(S))) else [])
    if len(sys.argv)>4: B=[int(x) for x in sys.argv[4].split(',')]
    print(' shown: '+' || '.join(json.dumps(S[i]) for i in B))
    for (b,s),(q,e,k,f,nn,ys) in sorted(C.items(),reverse=True): print(' %-8s %-3s MLB n %4d %s (%s) ours n %d: '%(BN[b],SN[s],nn,' '.join('%.0f'%x for x in q),ys,k.sum())+' | '.join(' '.join('%.0f'%x for x in np.percentile(R[k,5+5*i],Q)) for i in B))
    for i in B: print(' who, under 50 and under 60 mph: '+' '.join('%s %.0f/%.0f'%(n0,*[100*(R[R[:,0]<z,4+5*i]==j).mean() for z in (50,60)]) for j,n0 in ((0,'P'),(1,'C'),(2,'1B'),(4,'3B'),(-1,'-'))))
