# 7b2g2a: the bat's speed, MLB's and the bench's: on fair balls, fouls, misses, by strikes, side, height, kind; and the exit fit (the gate's own) if the bat were MLB's.   python3 -W ignore bats.py NAME
from g3 import *; sys.argv=['x']; src=open(ME3+'/fit.py').read(); M=real((2024,2025)); M=M[M.game_pk.values%2==1].sample(240000,random_state=3).reset_index(drop=True); write(M); d=M; i=src.index("B0={"); j=src.index("S2=["); q0=m9q(); L0=q0['levers']; exec(src[i:j])
nm=AR3[1]; p=dict(B0) if nm=='g8' else json.load(open(ME3+'/out/fit-%s.json'%nm)); E=bench(p,'k'); EB=np.arange(30,121,5)
q=[.1,.5,.9]; g=lambda x:x[x.bat>=50].bat.quantile(q).values
def ln(l,f): a,b=M[f(M)],E[f(E)]; print('  %-22s MLB %s | ours less %s | under 50: %.1f %.1f'%(l,T(g(a),'%.1f'),T(g(b)-g(a),'%+.1f'),100*(a.bat<50).mean(),100*(b.bat<50).mean()))
ln('all',lambda x:x.c>=0); [ln(l,lambda x:x.c==k) for k,l in enumerate(('missed','foul','fair'))]; [ln('fair, strikes %d'%s,lambda x:(x.c==2)&(x.strikes==s)) for s in range(3)]; [ln('fair, ins %.1f'%a,lambda x:(x.c==2)&x.ins.between(a,b)) for a,b in zip(SD,SD[1:])]; [ln('fair, z %.1f'%a,lambda x:(x.c==2)&x.z.between(a,b)) for a,b in zip(HT,HT[1:])]; [ln('fair '+NT8[t],lambda x:(x.c==2)&(x.t==t)) for t in range(8)]
try: wr=wrong
except NameError: wr=None
m,x=fair(M),fair(E); print(nm,'wrong (hard.py)',wr and wr(x.ev,m.ev,np.r_[0,40:121:5]))
u=(x.bat.rank(method='first')-1)/len(x); nb=np.quantile(m.bat,u); y=x.ev+1.23*(nb-x.bat)*x.kp; print('  with MLB\'s bat speeds on fair balls (rank for rank): wrong %.2f; exit less %s; 95 up %+.1f'%(wr(y,m.ev,np.r_[0,40:121:5]) if wr else -1,T(y.quantile([.1,.25,.5,.75,.9]).values-m.ev.quantile([.1,.25,.5,.75,.9]).values,'%+.1f'),100*((y>=95).mean()-(m.ev>=95).mean())))
