# The game's flight beside the fit's, ball for ball (no draws).   SCR=.. python3 parity.py COPY ARM.json LAWS.json NAME
from law15 import *; import subprocess
t=D[1].sample(5000,random_state=1); np.column_stack([t.ev,t.la,t.p,t.aa,np.zeros(len(t))]).astype('<f4').tofile(S+'/pt.f32'); subprocess.run(['node','tools/lib/audit/r24-04jb4/hang.js',sys.argv[1],sys.argv[2],S+'/pt.f32',S+'/pt.out'],check=True)
o=np.fromfile(S+'/pt.out','<f4').reshape(-1,6); q=dict(Q0,**json.load(open(sys.argv[3]))[sys.argv[4]]); v=V(t); f=fly(v[0],v[1],start(*v,q),v[3],q); g=pd.cut(t.la,[10,15,20,30,40,50,65]).values
print(pd.DataFrame(dict(g=g,ground_ft=o[:,0]-f[1,0],ground_s=o[:,1]-f[1,2],five_ft=o[:,3]-f[0,0],five_s=o[:,2]-f[0,2])).groupby('g',observed=True).mean().round(3))
