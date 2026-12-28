# 7b2g1l step 4: what is left. (a) inches farther out for each mph slower inside a kind (hitter's cell, side, height, count held; pitcher free), MLB and m9; (b) the 10th's miss split into where the ball is met and the bat's turn at a place; (c) who the deep balls are.   python3 -W ignore tail.py [2026]
import sys,os
src=open('size.py').read().split("out={}")[0].replace("os.path.abspath(__file__)","'%s/x'"%os.getcwd()); exec(src)
Y=(2026,) if '2026' in sys.argv else (2024,2025); d=swings(None,Y); d=d[(d.bat_speed>=50)&d.front.notna()&d.ad.notna()].reset_index(drop=True); d['w']=WT[d.balls.clip(0,3).astype(int),d.strikes.clip(0,2).astype(int)]; d['pr']=((~d.R.astype(bool))*2+(~d.same.astype(bool))*1); d['cell']=(d.k*4+d.pr).astype(int); write(d); MEAS.clear(); MEAS.update(json.load(open(HERE+'/out/meas-m9.json'))); S=setup(json.load(open('out/door-m8.json'))); E=[told(d,run({**S,'seed':s},'tl')) for s in (1,2)]
print('##',Y,'(a) inches farther out a mph slower, touched balls')
for k in range(6):
    for p in [None]+(list(range(4)) if k in(3,4) else []):
        r=[]
        for x in [d]+E: m=((d.k==k)&(x.c>0)&x.front.notna()).values&((d.pr==p).values if p is not None else True); D=d[m]; b,V=reg(x.front.values[m],[-D.v.values,D.w.values,D.ins.values,D.z.values],[D.cell.values,pd.factorize(D.batter)[0]],pd.factorize(D.pitcher)[0],pd.factorize(D.batter)[0]); r.append((b[0],V[0,0]**.5))
        print('  %-10s %-4s MLB %+.3f (%.3f) | m9 %+.3f'%(KD[k],'' if p is None else PR[p],*r[0],np.mean([r[1][0],r[2][0]])))
print('(b) the 10th of 100, ours less MLB: whole = where met + turn at a place (ours reweighted to MLB\'s places in 2-inch bands)  (c) balls met under 20 in')
def wq(v,w,q=.1): o=np.argsort(v); c=np.cumsum(w[o])/w.sum(); return v[o][np.searchsorted(c,q)]
for k,p in ((3,1),(4,3),(4,1),(4,0),(3,2)):
    g=((d.k==k)&(d.pr==p)).values; M=d[g&(d.c>0).values]; o=[]
    for e in E:
        O=e[g&(e.c>0).values&e.ad.notna().values]; bn=lambda s:np.clip((s/2).astype(int),0,32); a,b=np.bincount(bn(M.front.values),minlength=33)/len(M),np.bincount(bn(O.front.values),minlength=33)/len(O); w=(a/np.maximum(b,1e-9))[bn(O.front.values)]; q=O.ad.quantile(.1); r=wq(O.ad.values,w); o.append((q-M.ad.quantile(.1),q-r,r-M.ad.quantile(.1),100*(O.front<20).mean()))
    o=np.mean(o,0); dp=M[M.front<20]; print('  %s %-7s whole %+.1f = where met %+.1f, turn at a place %+.1f | met under 20 in: MLB %.1f of 100, ours %.1f; of MLB\'s, under 60 mph %.0f of 100 (all touched %.0f), high %.0f (%.0f), fouls %.0f (%.0f)'%(PR[p],KD[k],o[0],o[1],o[2],100*(M.front<20).mean(),o[3],100*(dp.bat_speed<60).mean(),100*(M.bat_speed<60).mean(),100*(dp.z>3).mean(),100*(M.z>3).mean(),100*(dp.c==1).mean(),100*(M.c==1).mean()))
