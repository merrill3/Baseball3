# Balls in play: exit speed and 95+ mph by the bat's direction and by group, MLB beside ours; and the exit-speed curve.   hard.py REC..
from paper import *; M=pd.read_pickle('/root/w/mlbsw.pkl'); M=M[M.X&M.ev.notna()]; O=read(*sys.argv[1:]); O=O[O.r==2]; e=[-91,-30,-20,-10,0,10,20,30,91]
for g in range(3):
    m,o=M[M.g==g],O[O.g==g]; F=lambda f:' '.join(f(q) for a,b in zip(e,e[1:]) for q in [None]); 
    a,b=[np.clip(np.digitize(x.ad,e)-1,0,7) for x in (m,o)]
    print(GN[g],'by direction: balls % ',' '.join('%.0f/%.0f'%(100*(a==i).mean(),100*(b==i).mean()) for i in range(8)),'| mean mph',' '.join('%.0f/%.0f'%(m.ev[a==i].mean(),o.ev[b==i].mean()) for i in range(8)),'| 95+',' '.join('%.0f/%.0f'%(100*(m.ev[a==i]>=95).mean(),100*(o.ev[b==i]>=95).mean()) for i in range(8)),'| all 95+ %.1f/%.1f mean %.1f/%.1f'%(100*(m.ev>=95).mean(),100*(o.ev>=95).mean(),m.ev.mean(),o.ev.mean()))
q=[1,5,10,20,30,40,50,60,70,80,90,95,99]; print('exit speed at',q,': MLB',np.percentile(M.ev,q).round(1).tolist(),'ours',np.percentile(O.ev,q).round(1).tolist(),'| 95+ %.1f / %.1f'%(100*(M.ev>=95).mean(),100*(O.ev>=95).mean()))
