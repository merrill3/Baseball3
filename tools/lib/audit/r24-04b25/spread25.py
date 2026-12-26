# How far apart like balls come down: Savant's feet less our average flight's, beside our own draws (toss25.js), by launch; hits only and all; and MLB's split into park, day and ball (state.md 521).   SCR=.. python3 spread25.py BALLS TOSS.f32
import sys; sys.path.insert(0,'tools/lib/audit/r24-04b25'); from read25 import *
B=sys.argv[1]; b=balls(B); h=np.fromfile(S+f'/m/{B}.hang','<f4').reshape(-1,6); b['r'],b['h'],b['h5'],b['r5']=h[:,:4].T; b['out']=(b.k==0)&(b.events!='field_error'); t=toss(sys.argv[2],b).drop_duplicates('i').set_index('i'); b['lr']=t.lr; b['wt']=t.wt
b['e']=b.hit_distance_sc-np.where(b.out,b.r5,b.r); b['o']=b.lr-b.r; b['day']=b.home_team+b.game_date.astype(str); rob=lambda x:(x.quantile(.84)-x.quantile(.16))/2
def comp(e,k):
    q=e.groupby(k); n=q.size(); n=n[n>1]; m=q.mean()[n.index]; w=(q.var()[n.index]*(n-1)).sum()/(n-1).sum(); N=n.sum(); c=(N-(n**2).sum()/N)/(len(n)-1); g=(m*n).sum()/N; return max(0,((n*(m-g)**2).sum()/(len(n)-1)-w)/c)**.5,w**.5
print('launch | MLB hits: mean, middle 68 %, sd | MLB outs | ours: mean, 68 %, sd | MLB, all: day (and park), the ball itself, ft | balls')
for lo,hi in((8,11),(11,14),(14,17),(17,20),(20,24),(24,28),(28,32),(32,38),(38,45),(45,55)):
    q=b[b.la.between(lo,hi,inclusive='left')&(b.ev>=75)&(b.r>120)&(b.e.abs()<90)]; u,v=q[~q.out&(q.k<4)],q[q.out]; o=q[(q.wt==0)|(q.r<300)].o.dropna(); x=q.e-q.e.groupby([pd.cut(q.ev,12),q.out],observed=True).transform('mean'); d,w=comp(x,q.day)
    print('%2d..%-2d | %+5.1f %5.1f %5.1f | %+5.1f %5.1f %5.1f | %+5.1f %5.1f %5.1f | %4.1f %4.1f | %d'%(lo,hi,u.e.mean(),rob(u.e),u.e.std(),v.e.mean(),rob(v.e),v.e.std(),o.mean(),rob(o),o.std(),d,w,len(q)))
