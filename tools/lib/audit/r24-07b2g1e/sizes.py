# 7b2g1e part 2, BEFORE any point is scored: the sizes of the direction gates by hand pair, from MLB alone. Touched swings, bat 50 mph up, 6 kinds x 4 pairs, the middle and the 10th and 90th.
# Rule (written first): 1.0 for a middle and 2.0 for a tail, as the pooled gates have, unless MLB's own luck in that cell is larger: twice the root of (a 100,000-swing draw's scatter over root 6 for the six draws' mean, squared, + half the squared change of the cell from 2024 to 2025, hitters' mix and all). A cell is gated if it has 3,000 swings in 2024 and 2025 together.   python3 -W ignore sizes.py
import sys; sys.path.insert(0,'../r24-07b2g1b'); from lib import *
d=mlb((2024,2025),least=50); d=d[(d.c>0)&d.ad.notna()].copy(); d['pr']=((~d.R)*2+(~d.same.astype(bool))*1).astype(int); P=[.1,.5,.9]; PR=['RvR','RvL','LvL','LvR']; rng=np.random.default_rng(3); tot=len(mlb((2024,2025),least=0)); o={}
for k in range(6):
    for p in range(4):
        x=d[(d.k==k)&(d.pr==p)]; a=x.ad.values; n=len(a); m=max(30,int(n*100000/tot)); dr=np.array([np.quantile(rng.choice(a,m),P) for _ in range(200)]).std(0); y=np.quantile(x[x.yr==2024].ad if 'yr' in x else x[x.game_year==2024].ad,P)-np.quantile(x[x.yr==2025].ad if 'yr' in x else x[x.game_year==2025].ad,P); lk=2*np.sqrt(dr**2/6+y**2/2); s=np.maximum([2,1,2],lk)
        print('%-10s %s n %6d | a draw moves %s | 2024 less 2025 %s | sizes 10 50 90: %s%s'%(KD[k],PR[p],n,T(dr,'%.2f'),T(y,'%+.2f'),T(s,'%.2f'),'' if n>=3000 else '  NOT GATED'))
        if n>=3000: o['%s %s'%(PR[p],KD[k])]=[round(float(v),2) for v in s]
json.dump(o,open('out/sizes.json','w'),indent=0); print(len(o),'cells gated,',3*len(o),'gates')
