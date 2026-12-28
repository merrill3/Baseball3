# 7b2g1j part 3: m8 itself, unchanged, on fresh sets of draws (other seeds, other cuts of MLB's swings into hundreds of thousands): the spread a new reading shows.   python3 -W ignore fresh.py m8 [2026] [sets]
import os; os.chdir('../r24-07b2g1b'); import sys; sys.path.insert(0,'.'); from door import *
Y=(2026,) if '2026' in sys.argv else (2024,2025); NS=8; SZ=json.load(open('../r24-07b2g1e/out/sizes.json')); PR=['RvR','RvL','LvL','LvR']; Q=[.1,.5,.9]; CE=[(k,p) for k in range(6) for p in range(4) if SZ.get('%s %s'%(PR[p],KD[k])) is not None]; Z=np.array([SZ['%s %s'%(PR[p],KD[k])] for k,p in CE]); ND=3 if 2026 in Y else 6; F=swings(None,Y); ct={}; tot=[]; lv=np.array([(k,p)!=(1,2) for k,p in CE])
for S in range(NS):
    G=F.sample(frac=1,random_state=500+S).reset_index(drop=True); R=[]
    for q in range(ND):
        d=G.iloc[q*100000:(q+1)*100000].reset_index(drop=True); write(d); e=told(d,run({**setup(json.load(open('out/door-%s.json'%sys.argv[1]))),'seed':1000+S*20+q},'fr')); pr=((~d.R)*2+(~d.same.astype(bool))*1).values; i=(d.bat_speed>=50).values; W_=i&(d.c>0)&d.ad.notna(); U=i&(e.c>0); R.append([e[U&(d.k==k)&(pr==p)].ad.quantile(Q).values-d[W_&(d.k==k)&(pr==p)].ad.quantile(Q).values for k,p in CE])
    R=np.array(R); m,s=R.mean(0),R.std(0,ddof=1)/np.sqrt(ND); f=np.abs(m)>Z; p=np.abs(m)-Z>2*s; tot.append((f.sum(),p.sum(),f[lv].sum(),p[lv].sum(),m))
    for i,j in zip(*np.nonzero(f)): n='%s %s %s'%(PR[CE[i][1]],KD[CE[i][0]],('10th','middle','90th')[j]); a=ct.setdefault(n,[0,0,[]]); a[0]+=1; a[1]+=p[i,j]; a[2].append(m[i,j])
print('##',Y,'m8 on %d fresh sets of %d draws: fails %s | past the draws\' luck %s | without the left v left sinker %s | %s'%(NS,ND,*[' '.join(str(t[i]) for t in tot) for i in range(4)]))
for n,a in sorted(ct.items(),key=lambda x:-x[1][0]): print('  %-26s failed %d of %d sets, past luck %d; mean when failed %+.2f'%(n,a[0],NS,a[1],np.mean(a[2])))
M=np.mean([t[4] for t in tot],0); f=np.abs(M)>Z; print('  all sets together (%d draws): fails %d: %s'%(NS*ND,f.sum(),' | '.join('%s %s %s %+.2f'%(PR[CE[i][1]],KD[CE[i][0]],('10th','middle','90th')[j],M[i,j]) for i,j in zip(*np.nonzero(f)))))
np.save('/root/w/fresh-%d.npy'%Y[0],M)
