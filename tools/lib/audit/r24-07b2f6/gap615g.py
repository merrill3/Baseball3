# 7b2f6j (615): 610's weighting (its cells) on the same seasons as mine: cells of direction, speed and launch, coarse to fine.   python3 -W ignore gap615g.py
from gap615e import *
A=mlb('v0-O').drop_duplicates('i')
def cells(B,A,d,E_,L):
    k=lambda x:((x.R.values*60+np.digitize(x.g,d))*20+np.digitize(x.ev,E_))*20+np.digitize(x.la,L); a,b=k(B),k(A); m=max(a.max(),b.max())+1; x,y=np.bincount(a,minlength=m)/len(a),np.bincount(b,minlength=m)/len(b); w=(y/np.maximum(x,1e-12))[a]; return 1000*np.average(B.t,weights=w)
F5,F2=np.arange(-42.5,43,5),np.arange(-42.5,43,2.5); E3,E8=[70,85,95],[50,60,70,75,80,85,90,95,100,105]; L3,L8=[-20,-5,3],[-45,-30,-20,-12,-6,-2,2,5,7.5]
for nm,B in (('exact directions',ball(D['g8'])),('Savant\'s writing',ball(DS['g8']))): print(nm,'as played %.1f | 610\'s cells: direction %.1f, with speed %.1f, with launch %.1f | finer speed and launch %.1f | the model %.1f'%(1000*B.t.mean(),cells(B,A,F2,[],[]),cells(B,A,F2,E3,[]),cells(B,A,F5,E3,L3),cells(B,A,F5,E8,L8),1000*np.average(B.t,weights=wt(B,A,X4))))
