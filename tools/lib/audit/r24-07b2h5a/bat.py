# 7b2h5a (584): the topspin a bat gives MLB's own low balls, from the push alone: velocity after (exit speed, launch) less velocity before (the pitch, its fall from its own flight); the push across the line of centers turns a solid ball 2.5 times over. The line of centers follows from the friction rule:
#   the surfaces stop slipping (grip g: 2/7 of the slip, rolling; 2/7 x 1.405 the lab's), or slide at mu. In the plane of the swing (sideways parts left out).   python3 -I bat.py
import glob,numpy as np,pandas as pd
C='game_date pitch_type launch_speed launch_angle vy0 vz0 ay az release_spin_rate spin_axis release_speed bat_speed attack_angle type description pfx_z'.split(); R=np.pi/180; RPM=22/15/.121*30/np.pi; PC=[.1,.25,.5,.75,.9]
def load():
    d=pd.concat([pd.read_csv(f,usecols=C,encoding='utf-8-sig',low_memory=False) for f in glob.glob('/root/w/bip/*.csv')]); d=d[(d.type=='X')&~d.description.str.contains('bunt',na=False)].dropna(subset=['launch_speed','launch_angle','vy0','bat_speed','attack_angle','release_spin_rate','spin_axis']); d['y']=d.game_date.str[:4].astype(int)
    d=d[(d.bat_speed>50)&(d.launch_speed>=30)].copy(); T=(-d.vy0-np.sqrt(d.vy0**2-2*d.ay*(50-2)))/d.ay; vy=-(d.vy0+d.ay*T); vz=d.vz0+d.az*T; d['pv']=np.hypot(vy,vz)*15/22; d['fall']=np.degrees(np.arctan2(-vz,vy)); d['back']=-d.release_spin_rate*np.cos(d.spin_axis*R)/RPM   # axis 180 = pure backspin; mph at the rim. The gyro part isn't in it
    return d
def solve(d,g=2/7,mu=.5,la=None):   # the angle of the line of centers, topspin (rpm), and the speed given back along it (q)
    L=(d.launch_angle if la is None else la)*R; o=d.launch_speed; ox,oz=o*np.cos(L),o*np.sin(L); bx,bz=-d.pv*np.cos(d.fall*R),-d.pv*np.sin(d.fall*R); A=d.attack_angle*R; Vx,Vz=d.bat_speed*np.cos(A)-bx,d.bat_speed*np.sin(A)-bz; X,Z=ox-bx,oz-bz; p=d.back
    # collide(): across t=(-n,c): slip = g(V.t - p), and slip = push.t   ->  a n + b c = -g p
    a,b=g*Vx-X,Z-g*Vz; r=np.hypot(a,b); k=np.arctan2(b,a); s=np.clip(-g*p/r,-1,1); t1=np.arcsin(s)-k; t2=np.pi-np.arcsin(s)-k; w=lambda t:(t+np.pi)%(2*np.pi)-np.pi; t1,t2=w(t1),w(t2); t=np.where(np.cos(t1)>np.cos(t2),t1,t2)
    def out(t): n,c=np.sin(t),np.cos(t); return -X*n+Z*c,X*c+Z*n,Vx*c+Vz*n
    sl,push,w_=out(t); f=np.arctan2(Z,X); slide=np.abs(sl)>mu*push; t=np.where(slide,f-np.sign(sl)*np.arctan(mu),t); sl,push,w_=out(t); return pd.DataFrame(dict(tilt=np.degrees(t),rpm=(p+2.5*sl)*RPM,q=push/w_-1,slide=slide,ratio=np.abs(sl)/push,V=np.hypot(Vx,Vz)),index=d.index)
pc=lambda v,k='%6.0f':' '.join(k%x for x in np.nanpercentile(v,[100*p for p in PC])); B=((-90,-60),(-60,-45),(-45,-30),(-30,-15),(-15,-5),(-5,5)); line=lambda d:np.clip(-5314-158*d.launch_angle+138.8*d.attack_angle+53.9*d.launch_speed,-6000,9000)
if __name__=='__main__':
    D=load(); print('balls with everything measured',len(D),'by year',D.y.value_counts().to_dict()); print('percentiles 10 25 50 75 90. Topspin, rpm, + over the top')
    for Y in ((2024,2025),(2026,)):
        d=D[D.y.isin(Y)&(D.launch_angle<5)]; F={'rolls (2/7)':solve(d),'lab grip (e .405)':solve(d,2/7*1.405),'... slides at .3':solve(d,2/7*1.405,.3),'... at .15':solve(d,2/7*1.405,.15)}; ln=line(d); st=line(d.assign(launch_angle=d.launch_angle.clip(lower=-30)))
        for a,b in B:
            m=(d.launch_angle>=a)&(d.launch_angle<b); print('%s launch %d to %d: %d balls, exit %s | bat speed %.0f, pitch at the plate %.0f'%(Y,a,b,m.sum(),pc(d.launch_speed[m]),d.bat_speed[m].median(),d.pv[m].median())); print('   %-20s %s'%("today's line",pc(ln[m]))); print('   %-20s %s'%('stop at -30',pc(st[m])))
            for n,s in F.items(): s=s[m]; print('   %-20s %s | slides %3.0f of 100 | off centre, deg %s | speed given back %s'%(n,pc(s.rpm),100*s.slide.mean(),pc(s.tilt,'%4.0f'),pc(s.q,'%5.2f')))
