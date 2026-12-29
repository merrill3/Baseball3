# 7b2t part 4: 2026, opened once. Both fits as told in told26.pkl, 636's rule beside.   python3 -I -W ignore judge.py > out/judge.txt
import sys,os,hashlib; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from fitlib import *
print('told26.pkl',hashlib.sha256(open(D_+'told26.pkl','rb').read()).hexdigest()[:16],'| out2026.pkl',hashlib.sha256(open(D_+'out2026.pkl','rb').read()).hexdigest()[:16])
f,S1,c,T=pd.read_pickle(D_+'told26.pkl'); O1,O2=pd.read_pickle(D_+'out2026.pkl'); o1=O1.set_index('id').loc[f.id]; o2=O2.set_index('id').loc[S1.id]; mk1=(o1.lead=='made').values; mk2=(o2.e2==4).values; g=(o1.go.values,((o2.e1>=3)|(o2.e1==0)).values*1.); u=(o1.bout.values,((o2.e1==0)&(o2.ob1<4)).values*1.); mk=(mk1,mk2)
F1,F2=pd.read_pickle(D_+'cov.pkl'); Q1,Q2=pd.read_pickle(D_+'out2425.pkl'); old=Data((2024,2025),draws=1)
TT=('one set','each its own'); score_={t:[0,0,[]] for t in TT+('636',)}
def tell(t,n,k,obs,p,cnt=False):   # inside two errors, or inside the told 5 to 95
    if cnt: e=max(obs,1)**.5; lo,hi=max(0,p-1.64*max(p,.5)**.5),p+1.64*max(p,.5)**.5; ok=abs(obs-p)<=2*e or lo<=obs<=hi; s='%5.1f (%.1f to %.1f)'%(p,lo,hi)
    else: e=np.sqrt(max(obs*(1-obs),.25/k)/k); w=1.64*np.sqrt(p*(1-p)/k); ok=abs(obs-p)<=2*e or abs(obs-p)<=w; s='%5.1f (%.0f to %.0f)'%(100*p,100*max(0,p-w),100*(p+w))
    score_[t][0]+=ok; score_[t][1]+=1; 
    if not ok: score_[t][2].append(n)
    return s+(' in ' if ok else ' OUT')
def go(n,j,k,q=None):
    N=k.sum(); m=g[j][k].mean(); e=np.sqrt(max(m*(1-m),.25/N)/N); print('  %-34s %5.1f (%.1f) [%d of %d]%s | '%(n,100*m,100*e,g[j][k].sum(),N,'' if q is None else ' ; 24-25 %5.1f'%(100*q))+' | '.join(tell(t,n,N,m,T[t][j][('go','cgo')[j]][k].mean()) for t in TT)+(' | '+tell('636',n,N,m,T['636'][0][k].mean()) if j==0 else ''))
def outs(n,j,k): m=u[j][k].sum(); tr=g[j][k].sum(); print('  %-34s %d outs of %d tries, %.1f of 100 | '%(n,m,tr,100*m/max(1,tr))+' | '.join(tell(t,n+' (outs)',0,m,T[t][j][('o','co')[j]][k].sum(),True) for t in TT)+(' | '+tell('636',n+' (outs)',0,m,T['636'][1][k].sum(),True) if j==0 else ''))
print('HE GOES of 100, 2026 (error) [he went, plays] | one set (told 5 to 95) | flies and singles each their own | 636\'s rule')
for i,(n,j,k) in enumerate(c): go(n,j,k&mk[j],old.g[i]/old.n[i])
print('  -- together'); s2=f.st.isin(['2nd & 3rd','full, from 2nd']).values
R=[('from second, all',0,s2),('from first, third ahead',0,(f.st=='1st & 3rd').values),('from first, second ahead',0,(f.st=='1st & 2nd').values),('from second, 2nd & 3rd',0,(f.st=='2nd & 3rd').values),('from second, full',0,(f.st=='full, from 2nd').values)]+[('from second, %s'%n,0,s2&(f.pos==i).values) for i,n in FLD]
nf=~((S1.outs==2)&(S1.full==1)).values; R+=[('singles, under two',1,(S1.outs<2).values),('singles, two out',1,(S1.outs==2).values&nf)]
for n,j,k in R: go(n,j,k&mk[j])
print('  -- his speed, from second, fifths'); b=[0,26.2,27.1,27.8,28.6,99]
for a,z in zip(b[:-1],b[1:]): go('speed %.1f up'%a,0,s2&(f.v>=a).values&(f.v<z).values&mk1)
print('HIS OUTS, 2026 (told 5 to 95)')
for n,j,k in R: outs(n,j,k&mk[j])
print('THE BATTER TAKES SECOND where both moved up safe (his outs there apart)')
for n,k in (('all',nf),('under two',(S1.outs<2).values),('two out',(S1.outs==2).values&nf)): k=k&mk2&(o2.e1==3).values; m=(o2.eb.values[k]==2).mean(); print('  %-34s %5.1f [%d]; out trying %d | '%(n,100*m,k.sum(),(o2.eb.values[k]==0).sum())+' | '.join(tell(t,'batter, '+n,k.sum(),m,T[t][1]['cbat'][k].mean()) for t in TT))
print('THE MAN ON FIRST ENDS ON THIRD OR PAST, every single, whatever the lead did (full counts with two out left out)')
for n,k in (('under two',(S1.outs<2).values),('two out',(S1.outs==2).values&nf)): m=g[1][k]-u[1][k]; print('  %-34s %5.1f [%d] | '%(n,100*m.mean(),k.sum())+' | '.join('%5.1f'%(100*(T[t][1]['go'][k]-T[t][1]['o'][k]).mean()) for t in TT)+' (not scored: the lead\'s own miss is in it)')
print('THE LEAD ON THIRD, short flies (under 290), 2026: goes of 100, MLB | the bench under the game\'s rule'); l=(o1.lead!='stayed').values; t3=(f.st!='1st & 2nd').values
for i,n in FLD: k=t3&(f.pos==i).values&(f.far<290).values; print('  %-34s %5.1f (%.1f) [%d] | %5.1f'%(n,100*l[k].mean(),100*np.sqrt(l[k].mean()*(1-l[k].mean())/k.sum()),k.sum(),100*T['one set'][0]['lead'][k].mean()))
print('ROWS IN: '+' ; '.join('%s %d of %d'%(t,a,b_) for t,(a,b_,_) in score_.items()))
for t,(a,b_,x) in score_.items(): print('  out, %s: '%t+'; '.join(x))
G,O,gg,oo,nn=0,0,0,0,0
