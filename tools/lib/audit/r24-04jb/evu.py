# MLB's exit speed by launch less the bat's angle: the 5 25 50 75 95th, for balls in play; beside what the ball would do met square with the same bat and pitch (the collision, coll.py), and the collision at that launch.   SCR=.. python3 evu.py
import os,sys,numpy as np,pandas as pd; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-04b15c'); from coll import hit
S=os.environ['SCR']; UB=[-95,-60,-45,-30,-20,-10,0,10,20,30,40,50,60,70,95]; Q=[5,25,50,75,95]; T='FF SI FC SL ST CU CH FS'.split(); RIDE=dict(zip(T,[15.8,8,7.2,1.4,.2,-9.3,5.2,3]))
def con():
    d=pd.read_pickle(S+'/m/con.pkl'); d=d[d.fair].copy(); g=np.radians(d.vaa*-1); r=1.25*d.t.map(RIDE).values
    vb,va,dn,at=.915*d.release_speed.values,d.bat_speed.values,-d.vaa.values,d.attack_angle.values; f0=np.arctan2(vb*np.sin(np.radians(dn))+va*np.sin(np.radians(at)),vb*np.cos(np.radians(dn))+va*np.cos(np.radians(at)))
    d['e0']=hit(f0,vb,va,dn,at,r,E0=.2242,ES=.00091,MU=.3)[1]; d['e']=hit(np.arcsin(np.clip(d.D/2.7,-1,1)),vb,va,dn,at,r,E0=.2242,ES=.00091,MU=.3)[1]; d['u']=d.launch_angle-d.attack_angle; d['b']=2.7*np.sin(np.arcsin(np.clip(d.D/2.7,-1,1))-f0); return d
if __name__=='__main__':
    d=con(); print(len(d),'balls'); print('launch less bat | share | exit 5 25 50 75 95 | of the square hit, 5 25 50 75 95 | the collision alone, of the square hit | inches off (closing)')
    for a,b in zip(UB,UB[1:]):
        x=d[(d.u>=a)&(d.u<b)]; print('%4d %4d %5.1f | '%(a,b,100*len(x)/len(d))+' '.join('%5.1f'%v for v in np.percentile(x.launch_speed,Q))+' | '+' '.join('%.3f'%v for v in np.percentile(x.launch_speed/x.e0,Q))+' | %.3f | %.2f'%((x.e/x.e0).median(),x.b.median()))
