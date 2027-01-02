import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v35/fouls')
from lib import *
d=load('bip'); print('fair, Colorado out',len(d),'| tracked speed+launch %.1f'%(100*d.trk.mean()),'| bat-tracked %.1f'%(100*d.bt.mean()),'| both %.1f'%(100*(d.trk&d.bt).mean()))
for y in (2024,2025,2026): q=d[d.y==y]; print(' ',y,'n',len(q),'bat-tracked %.1f'%(100*q.bt.mean()))
q=d[d.trk&d.bt&d.spray.notna()]
for R in (True,False):
    s=q[q.R==R]; pull=s.spray*(-1 if R else 1)  # R pulls to left (spray -), so pull = -spray for R
    print('stand','R' if R else 'L','n',len(s),'corr(raw attack_direction, pull spray) %.3f'%np.corrcoef(s.adraw,pull)[0,1],'| raw ad mean %.1f sd %.1f pcts 1,10,50,90,99:'%(s.adraw.mean(),s.adraw.std()),np.round(np.percentile(s.adraw,[1,10,50,90,99]),1))
    bins=[-99,-20,-10,-5,0,5,10,20,99]; c=pd.cut(s.adraw,bins); g=pull.groupby(c,observed=True); print('   raw ad bin: mean pull spray',' | '.join('%s %.1f n=%d'%(k,v,n) for k,v,n in zip(g.mean().index.astype(str),g.mean().values,g.size().values)))
    print('   corr(raw ad, depth) %.3f'%np.corrcoef(s.adraw,s.dep)[0,1])
