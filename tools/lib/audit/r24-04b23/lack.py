# Where our balls' missing hits are (MLB's hitters' chances on them): ours, then with MLB's launch, then MLB's exit speed at each launch too; what is left is direction.   SCR=.. python3 lack.py FIT.json
from sim23 import *
M=mlb(); p=dict(P0); p.update(json.load(open(sys.argv[1]))); v=prep(rows()); o=play(v,p); m=(o['fair']>0)&(abs(o['pull'])<45); k=ixx(o['ev'][m],o['la'][m],o['pull'][m]); w=o['fair'][m]
b=pd.read_pickle(S+'/m/bip.pkl'); b=b[~b.bunt&(b.home_team!='COL')&b.launch_speed.notna()&b.launch_angle.notna()&(b.pull.abs()<=45)]; kb=ixx(b.launch_speed.values,b.launch_angle.values,b.pull.values); A=np.bincount(k,w,12960).reshape(20,36,18); B=np.bincount(kb,minlength=12960).reshape(20,36,18)*1.; A/=A.sum(); B/=B.sum(); H4=[h.reshape(20,36,18) for h in M['hit']]
h=lambda X:' '.join('%.2f'%(100*(X*g).sum()) for g in H4)+'  all %.2f'%(100*sum((X*g).sum() for g in H4)); R=lambda a,b:np.where(a>0,b/np.maximum(a,1e-12),0)
L=A*R(A.sum((0,2)),B.sum((0,2)))[None,:,None]; E=A*R(A.sum(2),B.sum(2))[:,:,None]; print('ours',h(A)); print('+ launch',h(L)); print('+ launch and exit',h(E)); print('MLB',h(B)); D=H4[1]
la=np.arange(36)*3-18
print('launch: share % MLB / ours, doubles for 100 balls MLB / ours / ours with MLB exit there');
for a,c in((0,6),(6,9),(9,12),(12,15),(15,18),(18,22),(22,36)): f=lambda X:(X*D)[:,a:c].sum()*100; print('%4d to %3d: %5.2f %5.2f | %.2f %.2f %.2f | exit mean %.1f %.1f'%(la[a],la[c-1]+3,100*B[:,a:c].sum(),100*A[:,a:c].sum(),f(B),f(A),f(E),*[(X[:,a:c].sum((1,2))*(np.arange(20)*4+42)).sum()/X[:,a:c].sum() for X in(B,A)]),'| pull -45..45 in tens',' '.join('%.0f/%.0f'%(100*B[:,a:c,z:z+2].sum()/B[:,a:c].sum(),100*A[:,a:c,z:z+2].sum()/A[:,a:c].sum()) for z in range(0,18,2)))
