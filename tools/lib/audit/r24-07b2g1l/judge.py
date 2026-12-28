# 7b2g1l steps 0 and 3: points on the same eight fresh sets of draws (fresh.py's), gates read on the bench's swings (MLB's bat 50 mph up) and on swings 60 mph up on both sides.   python3 -W ignore judge.py [2026]
import os; HERE=os.getcwd(); os.chdir('../r24-07b2g1b'); import sys; sys.path.insert(0,'.'); from door import *
Y=(2026,) if '2026' in sys.argv else (2024,2025); NS=8; SZ=json.load(open('../r24-07b2g1e/out/sizes.json')); PR=['RvR','RvL','LvL','LvR']; Q=[.1,.5,.9]; CE=[(k,p) for k in range(6) for p in range(4) if SZ.get('%s %s'%(PR[p],KD[k])) is not None]; Z=np.array([SZ['%s %s'%(PR[p],KD[k])] for k,p in CE]); ND=3 if 2026 in Y else 6; F=swings(None,Y); lv=np.array([(k,p)!=(1,2) for k,p in CE]); NM=['%s %s'%(PR[p],KD[k]) for k,p in CE]; J=('10th','middle','90th')
ST={}
for n in ('m8','m9'): MEAS.clear(); MEAS.update(json.load(open('../r24-07b2g1i/out/meas-m8.json' if n=='m8' else HERE+'/out/meas-m9.json'))); ST[n]=setup(json.load(open('out/door-m8.json')))
R={(n,l):[] for n in ST for l in (50,60)}; share=[]
for S in range(NS):
    G=F.sample(frac=1,random_state=500+S).reset_index(drop=True); r={a:[] for a in R}
    for q in range(ND):
        d=G.iloc[q*100000:(q+1)*100000].reset_index(drop=True); write(d); pr=((~d.R)*2+(~d.same.astype(bool))*1).values; i=(d.bat_speed>=50).values
        for n in ST:
            e=told(d,run({**ST[n],'seed':1000+S*20+q},'ju')); W_=i&(d.c>0)&d.ad.notna(); U=i&(e.c>0)
            for l in (50,60):
                w,u=(W_,U) if l==50 else (W_&(d.bat_speed>=60),U&(e.bat>=60)); r[n,l].append([e[u&(d.k==k)&(pr==p)].ad.quantile(Q).values-d[w&(d.k==k)&(pr==p)].ad.quantile(Q).values for k,p in CE])
            if S==0: share.append((n,[100*(d[W_].bat_speed<60).mean(),100*(e[U].bat<60).mean()],d[W_].bat_speed.quantile([.05,.1,.5]).values,e[U].bat.quantile([.05,.1,.5]).values))
    for a in R: R[a].append(np.array(r[a]))
print('##',Y,'swings under 60 mph, of 100 touched: MLB %s'%T(np.mean([s[1][0] for s in share])[None],'%.1f'),'| ours',{n:round(np.mean([s[1][1] for s in share if s[0]==n]),2) for n in ST},'| bat speed at 5 10 50 of 100: MLB',T(share[0][2]),'ours',T(share[0][3]))
for (n,l),X in R.items():
    X=np.array(X); m,s=X.mean(1),X.std(1,ddof=1)/np.sqrt(ND); f=(np.abs(m)>Z)&lv[:,None]; p=(np.abs(m)-Z>2*s)&lv[:,None]; M=m.mean(0); print('## %s %s, %s: of 60, fails %s | past the draws\' luck %s | sets that meet 2 and 1: %d of 8'%(n,Y,'as the gates stand' if l==50 else '60 mph up, both sides',' '.join(map(str,f.sum((1,2)))),' '.join(map(str,p.sum((1,2)))),((f.sum((1,2))<=2)&(p.sum((1,2))<=1)).sum()))
    c=f.sum(0); o=sorted(zip(*np.nonzero(c)),key=lambda t:-c[t]); print('   '+' | '.join('%s %s %d of 8 (%+.2f)'%(NM[i],J[j],c[i,j],M[i,j]) for i,j in o)); g=(np.abs(M)>Z)&lv[:,None]; print('   all sets together fails %d: %s'%(g.sum(),' | '.join('%s %s %+.2f'%(NM[i],J[j],M[i,j]) for i,j in zip(*np.nonzero(g))))); print('   LvL sinker (set aside)',T(M[NM.index('LvL sinker')],'%+.2f'),'| mean size of miss over its gate, 60 gates: %.2f'%(np.abs(M)/Z)[lv].mean()); np.save('/root/w/ju-%s-%d-%d.npy'%(n,l,Y[0]),m)
    if l==50: [print('   %-10s %s'%(KD[k],' | '.join('%s %s'%(PR[p_],T(M[CE.index((k,p_))],'%+5.1f')) for p_ in range(4) if (k,p_) in CE))) for k in range(6)]
