# 7b2f58 (748): the chance a right model passes, from printed counts of 721 and 742 (no new count): each judging row drawn as three years of catches at its own rate; error = larger of the count's and the three years'.   python3 -I chance.py
import numpy as np
R=[(63,.65),(328,.45),(547,.19),(270,.20),(250,.08),(195,.11),(73,.068),(120,.16),(82,.21),(288,.083),(170,.2),(60,.22),(122,.25),(115,.35),(1900,.3)]
g=np.random.default_rng(58); N=20000; two=np.zeros(N,int); three=np.zeros(N,int)
for n,p in R:
    k=max(1,n//3); x=g.binomial(k,p,(N,3))/k; q=x.mean(1); e=np.maximum(np.sqrt(np.maximum(q*(1-q),.5/n)/n),x.std(1,ddof=1)/3**.5); z=abs(q-p)/e; two+=z>2; three+=z>3
for m in range(4): print('at most %d of %d past two, none past three: %.3f'%(m,len(R),((two<=m)&(three==0)).mean()))
