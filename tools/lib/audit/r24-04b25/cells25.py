# Catches by where a ball comes down (rows, feet) and how long it hangs (columns): how many of the 36 biggest cells are within 3 points of MLB's (515's count).   SCR=.. python3 cells25.py NAME=TOSS.f32 ..   (needs SCR/m/balls.hang from r24-04jb4/hang.js)
import sys; sys.path.insert(0,'tools/lib/audit/r24-04b25'); from read25 import *
b=balls('balls'); h=np.fromfile(S+'/m/balls.hang','<f4').reshape(-1,6); b['r'],b['h']=h[:,0],h[:,1]; gb=b.bb_type.eq('ground_ball'); b['c']=((b.k==0)&~b.events.isin(['field_error'])&~gb&b.la.ge(8))*1.
R=[120,160,190,220,250,280,310,350,420]; H=[1,2,2.5,3,3.5,4,4.5,5,5.5,6.5]; f=lambda d:pd.Series(np.digitize(d.r,R)*100+np.digitize(d.h,H),index=d.index)
b=b[b.la.ge(8)]; b['cell']=f(b); m=b[(b.r>=120)&(b.r<420)&(b.h>=1)&(b.h<6.5)].groupby('cell').c.agg(['mean','size']); big=m['size'].nlargest(36).index
for a in sys.argv[1:]:
    n,v=a.split('='); t=toss(v,b); t=t[t.la>=8].copy(); t['cell']=b.cell.reindex(t.i).values; g=t.groupby('cell').caught.mean(); d=100*(g.reindex(big)-m['mean'].reindex(big)); print(n,'within 3 points: %d of 36 (smallest %d balls); within 2: %d; worst'%((d.abs()<=3).sum(),m['size'].reindex(big).min(),(d.abs()<=2).sum()),{(R[int(k)//100-1],H[int(k)%100-1]):round(x,1) for k,x in d.reindex(d.abs().nlargest(8).index).items()},'mean gap %.2f'%d.abs().mean())
