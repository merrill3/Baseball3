# 7b2q2: does any gate move? hbf less hb15, the same four seeds.   python3 -W ignore pairs.py > out/pairs.txt
import sys; sys.argv=sys.argv[:1]; from gates import *; X={a:both.ours(a,S,D) for a in ('hb15','hbf')}
for n,k,f,m,w,out in R: z=np.array([t(X['hbf'][X['hbf'].seed==s],k,f,out)[0]-t(X['hb15'][X['hb15'].seed==s],k,f,out)[0] for s in S]); e=max(z.std(ddof=1)/2,1e-9); print('%-34s %+5.1f (%.1f)%s'%(n,z.mean(),e,'  over two errors' if abs(z.mean())>2*e else ''))
