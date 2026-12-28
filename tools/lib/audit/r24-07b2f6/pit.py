# 7b2f6g (588): the pitcher's hot ball: of the low balls he has (even games of 2024-25; b1L with no hot ball for any: nh), hits of 100 by speed, MLB and ours; his share h that is had with no out over what ours is late on anyway.   python3 -W ignore pit.py ARM
from lib66 import *
E=(0,50,70,85,98,130); M=real(YR); o=toss(ARM[0],YR); o['pos']=o.who+1
def f(d): d=d[(d.pos==1)&~d.thru]; k=pd.cut(d.ev,E,labels=False,right=False); g=d.hit.gt(0).groupby(k); return 100*g.mean(),g.size()
g=M.ab//1000%2 if 'ab' in M else 0; a,n=f(M[g==0]); a1,_=f(M[g==1]); b,_=f(o); print('speeds',E); print('MLB even games',f5(a,'%.1f'),'n',f5(n)); print('MLB odd games ',f5(a1,'%.1f')); print('ours',f5(b,'%.1f')); print('share to add',f5(100*(a/100-b/100)/(1-b/100),'%.1f')); x=o[(o.pos==1)&~o.thru]; print('ours, seconds when he has it, middle by speed',f5(x.groupby(pd.cut(x.ev,E,labels=False,right=False)).t.median(),'%.2f'))
