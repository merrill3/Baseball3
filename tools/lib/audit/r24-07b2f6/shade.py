# 7b2f6g (588): the check on 583, and what shading toward this ball is worth: qJ (the written direction with as much error again), stG7 and stG14 (the rule's starts, each man .07 or .14 of the way toward the ball's line when it passes within 12 degrees of him); and the same for our seasons' balls.   python3 -W ignore shade.py
import numpy as np
r=np.random.default_rng(11); X=np.fromfile('/root/w/q.f32','f4').reshape(-1,7); J=X.copy(); J[:,2]=np.clip(X[:,2]+r.normal(0,3.5,len(X)),-46,46); J.tofile('/root/w/qJ.f32')
for q,s,o in (('q','st-F','st-G%d'),('qs','stsF','stsG%d')):
    D=np.fromfile('/root/w/%s.f32'%q,'f4').reshape(-1,7)[:,2]; S=np.fromfile('/root/w/%s.f32'%s,'f4').reshape(-1,16)
    for g in (7,14):
        T=S.copy()
        for k in (1,2,3): d=D-T[:,4*k]; T[:,4*k]+=np.where(np.abs(d)<12,g/100*d,0)
        T.astype('f4').tofile('/root/w/'+o%g+'.f32')
