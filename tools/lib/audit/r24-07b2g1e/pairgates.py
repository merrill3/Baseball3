# 7b2g1e part 2: the direction gates by hand pair (sizes: out/sizes.json, set before scoring), six draws of 100,000 as gates.py draws them; a gate over by no more than two of its mean's errors is inside luck.   python3 -W ignore pairgates.py POINT.. [2026] [all]
import os; HERE=os.getcwd(); os.chdir('../r24-07b2g1b'); import sys; sys.path.insert(0,'.'); from door import *
Y=(2026,) if '2026' in sys.argv else (2024,2025); SZ=json.load(open(HERE+'/out/sizes.json')); F=swings(None,Y).sample(frac=1,random_state=77).reset_index(drop=True); ND=6 if len(F)>=600000 else len(F)//100000; PR=['RvR','RvL','LvL','LvR']; Q=[.1,.5,.9]
for nm in [a for a in sys.argv[1:] if a not in('2026','all')]:
    R=[]
    for q in range(ND):
        d=F.iloc[q*100000:(q+1)*100000].reset_index(drop=True); write(d); e=told(d,run({**(setup(json.load(open('out/door-%s.json'%nm))) if nm!='base' else {}),'seed':q+1},'pg')); i=(d.bat_speed>=50).values; pr=((~d.R)*2+(~d.same.astype(bool))*1).values; W=i&(d.c>0)&d.ad.notna(); U=i&(e.c>0)
        R.append([[e[U&(d.k==k)&(pr==p)].ad.quantile(Q).values-d[W&(d.k==k)&(pr==p)].ad.quantile(Q).values for p in range(4)] for k in range(6)])
    R=np.array(R); m,s=R.mean(0),R.std(0,ddof=1)/np.sqrt(ND); bad=[]; 
    for k in range(6):
        for p in range(4):
            z=SZ.get('%s %s'%(PR[p],KD[k])); 
            if z is None: continue
            for j in range(3):
                o=abs(m[k,p,j])-z[j]
                if o>0: bad.append((o>2*s[k,p,j],'%s %s %s %+.2f (error %.2f, size %.2f)%s'%(PR[p],KD[k],('10th','middle','90th')[j],m[k,p,j],s[k,p,j],z[j],'' if o>2*s[k,p,j] else ' inside luck')))
    print('## %s %s, %d draws: fails %d of %d, %d of them past luck'%(nm,Y,ND,len(bad),3*len(SZ),sum(b[0] for b in bad))); print('   '+'\n   '.join(b[1] for b in bad))
    if 'all' in sys.argv: [print('   %-10s %s'%(KD[k],' | '.join('%s %s'%(PR[p],T(m[k,p],'%+5.1f')) for p in range(4)))) for k in range(6)]
