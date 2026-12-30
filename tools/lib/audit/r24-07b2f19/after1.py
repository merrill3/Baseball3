# 7b2f19 (685): chosen AFTER part 1's rows were seen. Reading 2 at 85 mph up by batter's side and where to the side; MLB/ours, of 1,000 low balls of that side at 85 up; and reading 2 with ours weighted to MLB's six cells of side and pitch place.
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib19 import *
M=mlb(); M=M[M.man>0]; O=ours(); k=min(1,9.7/(1000*((O.past>=0)&(O.who>=6)&O.hit).mean())); B=[-46,-30,-20,-10,-5,0,5,10,20,30,46]
M['p']=np.degrees(np.arctan2(M.x,M.yy)); M['u']=(M.man>=7)*1.; O['p']=np.degrees(np.arctan2(O.ox,O.oy)); O['u']=(O.who>=6)*np.where(O.past>=0,1-k,1.)
for d in (M,O): d['cell']=d.L*3+np.digitize(np.where(d.L==1,-1,1)*d.px,[-.28,.28])
M=M[M.px.notna()]; fa,fb=M.cell.value_counts(normalize=True),O.cell.value_counts(normalize=True); O['w']=O.cell.map(fa/fb)
for L in (0,1):
    a,b=M[(M.L==L)&(M.ev>=85)],O[(O.L==L)&(O.ev>=85)]; h=lambda d:np.histogram(d.p[d.u>0],B,weights=d.u[d.u>0])[0]*1000/len(d); print('LR'[1-L],' '.join('%d:%.0f/%.0f'%(B[i],x,y) for i,(x,y) in enumerate(zip(h(a),h(b)))))
for n,lo in (('all',0),('85 up',85),('95 up',95)):
    a,b=M[M.ev>=lo],O[O.ev>=lo]; i,j=np.abs(a.p)<10,np.abs(b.p)<10; x=[100*(a.u*i).sum()/a.u.sum(),100*(b.u*b.w*j).sum()/(b.u*b.w).sum(),1000*(a.u*i).mean(),1000*(b.u*b.w*j).sum()/b.w.sum()]; print(n,'on MLB\'s cells: of 100 untouched %.1f %.1f x%.2f; of 1,000 low balls %.1f %.1f x%.2f'%(x[0],x[1],x[1]/x[0],x[2],x[3],x[3]/x[2]))
