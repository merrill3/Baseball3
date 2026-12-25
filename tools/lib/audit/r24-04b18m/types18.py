# Homers in 100 balls in play by pitch type, and carry lost by side: an arm's balls matched to the pitch that was hit (exit speed, launch, batter's side).   SCR=.. python3 types18.py ARM,.. FROM-TO
import sys; sys.path.insert(0,__file__.rsplit('/',2)[0]+'/r24-04b15m'); from lib15 import *
N='FF SI FC SL ST CU CH FS'.split(); m=mlb([2024,2025,2026]); a,b=map(int,sys.argv[2].split('-')); hr=m.events=='home_run'
print('%-6s'%''+' '.join('%6s'%n for n in N)); print('%-6s'%'MLB'+' '.join('%6.2f'%(100*hr[m.t==n].mean()) for n in N))
for A in sys.argv[1].split(','):
    H=np.zeros(8); C=np.zeros(8); n=u=0
    for s in range(a,b+1):
        q=np.fromfile(f'{S}/pit/{A}-{s}.bip','<f4').reshape(-1,17); z=np.fromfile(f'{S}/pit/{A}-{s}.s15','<f4').reshape(-1,20); key=lambda e,l,h:np.round(e*10).astype(int)*100000+(np.round(l*10).astype(int)+2000)*2+h.astype(int); t=dict(zip(key(np.maximum(20,z[:,12]),np.clip(z[:,11],-80,89),z[:,4]),z[:,1].astype(int))); k=np.array([t.get(x,-1) for x in key(q[:,0],q[:,1],q[:,4])]); n+=len(k); u+=(k<0).sum(); h=q[:,5].astype(int)==11
        for i in range(8): H[i]+=h[k==i].sum(); C[i]+=(k==i).sum()
    print('%-6s'%A+' '.join('%6.2f'%x for x in 100*H/C)+'   unmatched %.1f %%'%(100*u/n))
