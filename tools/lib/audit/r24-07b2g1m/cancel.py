# 7b2g1m part 4: the pairs that cancel, r1 and m9 on the bench (r1's hitters): the high inside corner (over .3 ft inside, 3 ft up) and the rest, by kind, own-hand pairs and all.   python3 -W ignore cancel.py
import os,sys; HERE=os.path.dirname(os.path.abspath(__file__)); sys.argv=['x']; SRC=open(HERE+'/bench.py').read().split("def cut(")[0].replace("os.path.dirname(os.path.abspath(__file__))",'HERE'); exec(SRC)
R={}
for q in range(6):
    d=F.iloc[q*100000:(q+1)*100000].reset_index(drop=True); write(d); co=((d.ins>.3)&(d.z>3)).values; D={'MLB':d.assign(bt=d.bat_speed,e_=d.launch_speed)}
    for n in ST: e=told(d,run({**ST[n],'seed':2100+q},'pc')); D[n]=e.assign(bt=e.bat,e_=e.ev)
    for n,x in D.items():
        sq=x.e_/(1.23*x.bt+.2116*x.v)
        for w,i in (('corner',co),('rest',~co)):
            for l,j in (('four-seam',x.k==0),('own-hand sinker',(x.k==1)&d.same.astype(bool)),('slow',x.k>2),('all',x.k>=0)):
                m=i&j.values; f=m&(x.c==2).values&sq.notna().values; R.setdefault((l,w,n),[]).append([m.sum(),100*(x.c[m]==0).mean(),100*(x.c[m]==1).mean(),100*(x.c[m]==2).mean(),100*(sq[f]>=.8).mean(),x.e_[f].median()])
print('%-16s %-7s %-4s swings  missed  foul  fair  squared up of 100 fair  exit speed, middle'%('','','')); [print('%-16s %-7s %-4s %6d %s'%(*k,np.sum([a[0] for a in v]),T(np.mean([a[1:] for a in v],0),'%7.1f'))) for k,v in R.items()]
