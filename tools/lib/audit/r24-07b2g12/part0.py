# 7b2g12 (755) part 0: 752's and 752a's rows out of this reader.   python3 -I -B -W ignore part0.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib755 import *
m=theirs(); o=mine()
for n,q in (('MLB',m),('ours',o)):
    print(n,'swings',len(q),'fair, foul, missed',*(int((q.res==j).sum()) for j in (2,1,0)),'| of 100 missed, foul, fair',*('%.1f'%(100*(q.res==j).mean()) for j in range(3)),'| by season',{int(y):['%.1f'%(100*(g.res==j).mean()) for j in range(3)] for y,g in q.groupby('y')})
    print('   no bat speed, of 100: missed, foul, fair',*('%.1f'%(100*q.bs[q.res==j].isna().mean()) for j in range(3)),'| under 50 mph',*('%.1f'%(100*(q.bs[q.res==j]<50).mean()) for j in range(3)),'| a bat speed and no direction',*('%.1f'%(100*q.ad[(q.res==j)&q.bs.notna()].isna().mean()) for j in range(3)),'| touched, a bat speed and no depth %.1f'%(100*q.dep[(q.res>0)&q.bs.notna()].isna().mean()),'| fouls with no launch %.1f'%(100*q.la[q.res==1].isna().mean()))
    U=own(q,lim=10)
    for k in range(3): x=U[U.kind==k].reset_index(drop=True); print('  ',KN[k],'same pitch, a mph: missed, foul, fair',' | '.join('%+.2f (%.2f)'%fe(x,100.*(x.res==j).values,grid(x))[:2] for j in range(3)))
