# Flies hit alike, ours and MLB's: how far they carry (mean, spread) and how far a ball must carry to be a homer, by side (state.md 510a).   python3 -I hrwhy.py NAME=SEASONFILE ..
import pandas as pd,numpy as np,glob,sys
W='stand type events home_team launch_speed launch_angle hc_x hc_y hit_distance_sc'.split(); o=[]
for p in sorted(glob.glob('/root/b3-audit/ruled/pitches-2025-*')):
    d=pd.read_csv(p,sep='\t',usecols=W,low_memory=False); d[W[4:]]=d[W[4:]].apply(pd.to_numeric,errors='coerce').astype(float); o.append(d[(d.type=='X')&d.launch_angle.between(20,35)])
d=pd.concat(o).dropna(subset=W[4:]); r=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y)); T={'MLB':(d.launch_speed.values,d.launch_angle.values,np.where(d.stand=='R',-r,r),(d.events=='home_run').values,d.hit_distance_sc.values)}
for a in sys.argv[1:]: n,f=a.split('='); b=np.fromfile(f+'.bip','<f4').reshape(-1,17); b=b[(b[:,1]>=20)&(b[:,1]<=35)]; T[n]=(b[:,0],b[:,1],b[:,3],b[:,5]==11,b[:,7])
print('carry in ft at 100 mph and 28 degrees, a mph, spread of like balls | the distance where half leave the park, and how gradual (10 to 90 %)')
for s,u,v in(('other line',-46,-30),('other gap',-30,-15),('center',-15,15),('pull gap',15,30),('pull line',30,46)):
    for n,(e,l,p,h,q) in T.items():
        k=(p>=u)&(p<v)&(e>=92)&(e<110); x,y=e[k]-100,(l[k]-28)/10; X=np.column_stack([np.ones(k.sum()),x,y,y*y,x*y,x*x,(p[k]-(u+v)/2)/10]); b=np.linalg.lstsq(X,q[k],rcond=None)[0]; z=(q[k]-X@b); w=np.array([0.,.03]); D=(q[k]-375)/10; H=h[k]*1.
        t=np.zeros(2)
        for _ in range(40): P=1/(1+np.exp(-np.clip(t[0]+t[1]*D,-30,30))); G=np.column_stack([np.ones(len(D)),D]); t=t+np.linalg.solve(G.T@(G*(P*(1-P))[:,None])+np.eye(2)*1e-6,G.T@(H-P))
        print('  %-11s%-4s'%(s,n),'%6.1f  %.1f  %5.1f |'%(b[0],b[1],z.std()),'%6.0f  %4.0f'%(375-10*t[0]/t[1],10*4.39/t[1]),'| balls %d, homers %.1f %%'%(k.sum(),100*H.mean()))
