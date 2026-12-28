# 7b2g1j part 1: how many of the 63 pair gates does MLB fail against itself?   python3 -W ignore floor.py m8 [reps]
import os; HERE=os.getcwd(); os.chdir('../r24-07b2g1b'); import sys; sys.path.insert(0,'.'); from door import *
nm=sys.argv[1]; NR=int(sys.argv[2]) if len(sys.argv)>2 else 400; SZ=json.load(open('../r24-07b2g1e/out/sizes.json')); PR=['RvR','RvL','LvL','LvR']; Q=[.1,.5,.9]; CE=[(k,p) for k in range(6) for p in range(4) if SZ.get('%s %s'%(PR[p],KD[k])) is not None]; Z=np.array([SZ['%s %s'%(PR[p],KD[k])] for k,p in CE]); NM=['%s %s'%(PR[p],KD[k]) for k,p in CE]; rng=np.random.default_rng(12); SP=lambda x:T(np.quantile(x,[.1,.25,.5,.75,.9]),'%2.0f'); FULL={}; OUT={}
def qs(v,c):   # quantiles of v by cell c (0..), nan and -1 left out
    ok=(c>=0)&~np.isnan(v); v,c=v[ok],c[ok]; o=np.lexsort((v,c)); v,c=v[o],c[o]; n=np.bincount(c,minlength=len(CE)); st=np.cumsum(n)-n; r=np.empty((len(CE),3))
    for j,q in enumerate(Q): h=st+(n-1)*q; f=np.floor(h).astype(int); r[:,j]=v[f]+(h-f)*(v[np.minimum(f+1,len(v)-1)]-v[f])
    return r
for Y,ND in (((2024,2025),6),((2026,),3)):
    F=swings(None,Y).sample(frac=1,random_state=77).reset_index(drop=True); d=F.iloc[:ND*100000].reset_index(drop=True); e=[]
    for q in range(ND): x=d.iloc[q*100000:(q+1)*100000].reset_index(drop=True); write(x); e.append(told(x,run({**setup(json.load(open('out/door-%s.json'%nm))),'seed':q+1},'fl')))
    e=pd.concat(e,ignore_index=True); pr=((~d.R)*2+(~d.same.astype(bool))*1).values; code=np.full(24,-1); 
    for i,(k,p) in enumerate(CE): code[k*4+p]=i
    kk=d.k.values; c=np.where((d.bat_speed.values>=60)&(kk>=0)&(kk<6),code[np.clip(kk,0,5).astype(int)*4+pr],-1).astype(int); M=np.where(d.c>0,d.ad,np.nan); O=np.where((e.c>0)&(e.bat>=60),e.ad,np.nan); part=np.arange(len(d))//100000
    D=np.array([qs(O[part==q],c[part==q])-qs(M[part==q],c[part==q]) for q in range(ND)]); m,s=D.mean(0),D.std(0,ddof=1)/np.sqrt(ND); FULL[Y[0]]=(qs(M,c),s,M,c,d); QM,QO=qs(M,c),qs(O,c)
    print('##',Y,'%s itself: fails %d, past the draws\' luck %d'%(nm,(np.abs(m)>Z).sum(),(np.abs(m)-Z>2*s).sum()),'| touched swings a cell: least %d, middle %d'%(min(np.bincount(c[(c>=0)&~np.isnan(M)])),np.median(np.bincount(c[(c>=0)&~np.isnan(M)]))))
    ix={}
    for key in ('pitcher','batter'): g=pd.factorize(d[key])[0]; o=np.argsort(g,kind='stable'); n=np.bincount(g); ix[key]=(np.split(o,np.cumsum(n)[:-1]))
    def draw(key): G=ix[key]; return np.concatenate([G[t] for t in rng.integers(0,len(G),len(G))])
    A={k:[] for k in ix}; B={k:[] for k in ix}
    for _ in range(NR):
        for k in ix: j=draw(k); a=qs(M[j],c[j]); A[k].append(a-QM); B[k].append(qs(O[j],c[j])-a-(QO-QM))
    A={k:np.array(v) for k,v in A.items()}; B={k:np.array(v) for k,v in B.items()}
    def count(X,l):
        ss=s*np.sqrt(rng.chisquare(ND-1,(len(X),)+s.shape)/(ND-1)); f=np.abs(X)>Z; p=np.abs(X)-Z>2*ss; lv=[i for i,n in enumerate(NM) if n!='LvL sinker']; print('  %-58s fails %s (mean %.1f) | past the draws\' luck %s (mean %.1f) | without the LvL sinker %s ; %s'%(l,SP(f.sum((1,2))),f.sum((1,2)).mean(),SP(p.sum((1,2))),p.sum((1,2)).mean(),SP(f[:,lv].sum((1,2))),SP(p[:,lv].sum((1,2))))); return f,p
    print('  (whole spread, 10 25 50 75 90, of %d redraws)'%NR); ro=lambda X:X[rng.permutation(len(X))]
    a=A['pitcher']+ro(A['batter']); b=B['pitcher']+ro(B['batter'])
    count(A['pitcher'],'MLB alone, pitchers redrawn'); count(A['batter'],'MLB alone, hitters redrawn'); fa=count(a,'MLB alone, both: ONE sample against the truth'); fb=count(b,'paired, same pitches, both: ONE sample against the truth'); count(a-ro(a),'MLB alone, both: one redraw against another'); OUT[Y[0]]=(a,b,s,m)
    for key in ix:
        X=[]
        for _ in range(NR//2): z=rng.random(len(ix[key]))<.5; h=np.zeros(len(d),bool); h[np.concatenate([g for g,t in zip(ix[key],z) if t])]=True; X.append(qs(M[h],c[h])-qs(M[~h],c[~h]))
        count(np.array(X),'half the %ss against the other half'%key)
    for l,(f,p) in (('MLB alone',fa),('paired',fb)): t=f.mean(0); o=np.argsort(-t.ravel())[:12]; print('  fails most often, %s: %s'%(l,' | '.join('%s %s %.0f of 100'%(NM[i//3],('10th','middle','90th')[i%3],100*t.ravel()[i]) for i in o))); print('    by percentile, gates a draw: 10th %.1f, middle %.1f, 90th %.1f'%tuple(f.sum(1).mean(0)))
def judge(X,s,l): f=np.abs(X)>Z; p=np.abs(X)-Z>2*s; print('  %-46s fails %d (10th %d, middle %d, 90th %d), past the draws\' luck %d | %s'%(l,f.sum(),*f.sum(0),p.sum(),' | '.join('%s %s %+.1f%s'%(NM[i],('10th','middle','90th')[j],X[i,j],'**' if p[i,j] else '') for i,j in zip(*np.nonzero(f)))))
print('## real years, no redraw: the first as the model, judged by the second (the draws\' errors of the second)')
q24,s24,M,c,d=FULL[2024]; q26,s26=FULL[2026][:2]; judge(q24-q26,s26,'MLB 2024-25 judged by 2026'); y=d.yr.values; judge(qs(M[y==2024],c[y==2024])-qs(M[y==2025],c[y==2025]),s24*np.sqrt(2),'MLB 2024 judged by 2025'); sh=q24-q26; print('  the move itself, 2024-25 less 2026: mean 10 50 90 %s, spread %s'%(T(sh.mean(0)),T(sh.std(0),'%.2f')))
a26,b26,s2,m26=OUT[2026]; X=sh.mean(0)+b26; f=np.abs(X)>Z; ss=s2*np.sqrt(rng.chisquare(2,(len(X),)+s2.shape)/2); p=np.abs(X)-Z>2*ss; print('  a perfect model of 2024-25 on 2026: the league\'s mean move, and luck by people (paired): fails %s, past %s'%(SP(f.sum((1,2))),SP(p.sum((1,2)))))
a4,b4,s4,m4=OUT[2024]
for l,u,v in (('MLB alone',a4,a26),('paired',b4,b26)):
    v=v[rng.permutation(len(v))]; g=(np.abs(u)>Z)&(np.abs(v)>Z)&(np.sign(u)==np.sign(v)); g2=(np.abs(u)-Z>2*s4)&(np.abs(v)-Z>2*s2)&(np.sign(u)==np.sign(v)); w=sh.mean(0)+v; g3=(np.abs(u)>Z)&(np.abs(w)>Z)&(np.sign(u)==np.sign(w)); print('  the same gate failed in both sets of years, %s: %s (some in %.0f of 100 draws); past luck in both, in %.1f of 100; with the league\'s move, failed %s'%(l,SP(g.sum((1,2))),100*g.any((1,2)).mean(),100*g2.any((1,2)).mean(),SP(g3.sum((1,2)))))
np.savez('/root/w/f60-%s.npz'%nm,Z=Z,b4=b4,b26=b26,s4=s4,s26=s2,m4=m4,m26=m26,sh=sh,a4=a4,a26=a26); json.dump(NM,open('/root/w/f60n.json','w'))
