# 7b2g1 part 1.3: the ties inside one hitter's swings: direction and climb on the place in front, the pitch's place, by kind and side.   python3 -W ignore within.py "ARM" "SEEDS"
from lib46 import *
F={'MLB 2024-25':real(),'MLB 2026':real((2026,))}
for a in sys.argv[1].split(): F[a]=ours(a,sys.argv[2]); F[a]=F[a][F[a].fair]
def reg(e,c,X,g): dm=lambda v:v-v.groupby(g).transform('mean'); A=np.stack([dm(e[x]) for x in X],1); Y=dm(e[c]).values; b=np.linalg.lstsq(A,Y,rcond=None)[0]; return b,(Y-A@b).std(),Y-A@b
for n,d in F.items():
    d=d[d.groupby(['batter','y','R']).ad.transform('size')>=80]
    for R in (True,False):
        for k in [None]+list(range(6)):
            e=S(d,R) if k is None else S(d,R)[lambda z:z.k==k]; g=[e.batter,e.y]+([e.k] if k is None else []); a,s,r=reg(e,'ad',['front','ins','z'],g); b,t,q=reg(e,'aa',['front','ins','z'],g); c,u,_=reg(e,'aa',['ad'],g); w=(e.front-e.front.groupby(g).transform('mean')).std()
            print('%-11s %s %-9s front within %.2f | ad on front ins z %s left %.2f | aa %s left %.2f | rests tied %.2f | climb on dir %.2f left %.2f'%(n,'RL'[not R],'all' if k is None else KD[k],w,T(a,'%5.2f'),s,T(b,'%5.2f'),t,np.corrcoef(r,q)[0,1] if s>.1 else np.nan,c[0],u))
