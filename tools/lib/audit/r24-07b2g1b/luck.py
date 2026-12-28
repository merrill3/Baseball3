# 7b2g1b: the sandbox's own luck: fouls, misses and strikeouts of the point less the base, on four samples of MLB's swings; and the base with only the cube taken out of its when error.   python3 -W ignore luck.py POINT
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    sys_argv=__import__('sys').argv; nm=sys_argv[1]; sys_argv[1]='none'; src=open('told.py').read().split("print('## swings'")[0]; exec(src)
P=json.load(open('out/door-%s.json'%nm)); D=[]; C=[]
for s in (21,22,23,24):
    d=swings(100000,(2024,2025),seed=s); write(d); f=lambda e:np.r_[100*(e[e.c>0].c==1).mean(),100*(e[e.c>0].r==1).mean(),100*(e[e.c>0].r==2).mean(),[100*((e[e.k==k].c==0).mean()-(d[d.k==k].c==0).mean()) for k in range(6)],chain(e)]
    b,x,c=[f(told(d,run({**q,'seed':s},'l'))) for q in ({},setup(P),{'levers':{'TIMING.sdPow':0}})]; D.append([b,x,c,np.r_[100*(d[d.c>0].c==1).mean(),np.nan,np.nan,np.zeros(6),chain(d)]])
D=np.array(D); L='fouls glanced past | misses less MLB FF SI FC SL CU CH | strikeouts walks'; print(L)
for i,l in enumerate(('base',nm,'base, no cube','MLB')): print('%-14s'%l,T(D[:,i].mean(0),'%6.2f'))
for i,l in ((1,nm),(2,'no cube')): e=D[:,i]-D[:,0]; print('%-14s'%(l+' less base'),T(e.mean(0),'%+6.2f'),'\n         error',T(e.std(0,ddof=1)/2,'%6.2f'))
