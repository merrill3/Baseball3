# 7b2g5: the replay against the game itself: unglanced balls past a line, by depth, launch and side.   python -W ignore ctl.py
import sys; sys.argv=['x','c','-']; exec(open('fit8.py').read().split("if __name__")[0])
x=our8(seeds=(116,117)); x=x[np.isfinite(x.x)].reset_index(drop=True); x,D=ready(x,10**9); g,p,l=sent(x,D,ST0,K0,15.); u=(x.r>1).values; f=(x.r==2).values; q=past(x,D,p)
print('glanced told %.2f got %.2f'%(100*g.mean(),100*(x.r==1).mean())); print('unglanced past a line: replay %.2f game %.2f'%(100*q[u].mean(),100*f[u].mean()))
for n,c,b in (('depth',x.front0,[17,23,30,38,46]),('launch',x.lu,[-20,0,10,25,40,60]),('exit',x.eu,[60,75,85,95])): d=np.digitize(c,b); print(' by',n,T([100*q[u&(d==i)].mean() for i in range(len(b)+1)],'%.1f'),'game',T([100*f[u&(d==i)].mean() for i in range(len(b)+1)],'%.1f'))
print(' replay past the pull line %.2f, the other %.2f of 100'%(100*(p[u]>45).mean(),100*(p[u]<-45).mean()),'| game fair by 5 degrees less replay',T(H(x.land.values[u&~f])-H(p[u&(abs(p)<=45)]),'%+.0f'))
