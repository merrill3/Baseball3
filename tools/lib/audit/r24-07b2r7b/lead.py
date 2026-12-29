# 7b2r7b: do the lead's goes move where the rule can act, or where it can't?   python3 -W ignore lead.py > out/lead.txt      (written after gates.txt was read)
from count import *
def raw(a): d=pd.concat([pd.DataFrame(np.fromfile('%s/%s-%d.tag'%(D,a,s),'f4').reshape(-1,26).astype('f8'),columns=C).assign(y=s) for s in S],ignore_index=True); return d[(d.pos>=7)&~d.park.isin(OUT)&(d.isl==1)&(d.frm==3)]
A={a:raw(a) for a in ('hbf','hbs','hbr')}
print('the lead on third: goes of 100 [flies], by whether a man was behind him (alone: the rule never acts); change (error over seasons); outs of tries')
for n,c in (('none out, alone',lambda d:(d.outs==0)&(d.occ==4)),('none out, men behind',lambda d:(d.outs==0)&(d.occ>4)),('right, alone',lambda d:(d.pos==9)&(d.occ==4)),('right, men behind',lambda d:(d.pos==9)&(d.occ>4)),('all, alone',lambda d:d.occ==4),('all, men behind',lambda d:d.occ>4)):
    f=A['hbf'][c(A['hbf'])]; t='  %-22s hbf %.1f [%d], outs %.1f'%(n,100*f.go.mean(),len(f),100*(f.end==0).sum()/f.go.sum())
    for a in ('hbs','hbr'):
        g=A[a][c(A[a])]; z=np.array([100*(g[g.y==s].go.mean()-f[f.y==s].go.mean()) for s in S]); t+=' | %s %.1f [%d], %+.1f (%.1f), outs %.1f'%(a,100*g.go.mean(),len(g),z.mean(),z.std(ddof=1)/2,100*(g.end==0).sum()/g.go.sum())
    print(t)
