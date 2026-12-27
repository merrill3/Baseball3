# 7b2a: what the free rule looks like: middle, width, second bell by bat direction and turn (free7.py's fit).   python3 shape7.py
from free7 import *; import pickle
SETS,S=pickle.load(open('/root/w/free7.pkl','rb')); N=SETS['bat, turn']; P=S['bat, turn']; U=np.array([-70,-50,-35,-25,-15,-5,0,5,10,20,30,45.]); A=np.arange(-35,36,5.)
g=np.array([(a,u) for a in A for u in U]); D=dict(ad=J.array(g[:,0]),u=J.array(g[:,1])); o=[np.asarray(x).reshape(len(A),len(U)) for x in parts(P,D,N)]
for n,x in zip(('middle','width','share of the second bell','... from the first','... its width'),o):
    print(n); print('  bat |'+' '.join('%6d'%u for u in U)); 
    for a,r in zip(A,x): print('%5d |'%a+' '.join('%6.2f'%v if 'share' in n else '%6.1f'%v for v in r))
print('stays in front',dict(zip(KN.astype(int).tolist(),np.asarray(jax.nn.sigmoid(P['k'])).round(2).tolist())))
