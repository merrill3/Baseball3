# 7b2y3d4 (753): is gate (b)'s standard error (spread over draws) honest? Gaps between arms on single SPENT seasons, in those errors: a sound one has root mean square 1.   D=/root/w/r751 SEEDS=".." python3 calib753.py
import json,os,numpy as np
K=['fumble','wild','feedUp','catch','dropOut','dropIn']; S=os.environ['SEEDS'].split(); L=lambda a,s,x:json.load(open('%s/%s-%s.%s'%(os.environ['D'],a,s,x)))
def pz(a,s,k): n,c,_=L(a,s,'gd')[k]; q=L(a,s,'g3')['sq'][k]; p=c/n; return p,((q/n-p*p)/n)**.5
P=(('y8','joined3'),('y8n','joined3n'),('joined3','joined3n'),('y8','y8n')); T=[]
for k in K:
    z=[(pz(a,s,k)[0]-pz(b,s,k)[0])/np.hypot(pz(a,s,k)[1],pz(b,s,k)[1]) for s in S for a,b in P]; T+=z; print('%-8s rms %.2f largest %.2f'%(k,np.sqrt(np.mean(np.square(z))),max(map(abs,z))))
print('all: rms %.2f, past 3: %d of %d'%(np.sqrt(np.mean(np.square(T))),sum(abs(x)>3 for x in T),len(T)))
