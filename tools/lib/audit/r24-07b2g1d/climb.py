# 7b2g1d: the bat's climb, inside the 24 cells and one hitter, fair balls: place, side, height, rise; and whether a bat that has turned farther than its place says also climbs more. A degree of direction the camera reads is mostly its own error, so the tie is read three ways.   python3 -W ignore climb.py [2026]
import sys,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): src=open('rise.py').read().split("T0,M0=")[0]; exec(src)
E0=D[(D.c==2)&D.aa.notna()&D.launch_angle.notna()&D.p.notna()].copy(); E0=E0[E0.groupby('id').v.transform('size')>=20]; print('##',Y,len(E0))
def res(d,y,X):
    g=pd.factorize(d.id)[0]; n=np.bincount(g); dm=lambda A:A-np.column_stack([np.bincount(g,A[:,j])/n for j in range(A.shape[1])])[g]; X=dm(X); v=dm(np.asarray(d[y],float)[:,None])[:,0]; b=np.linalg.lstsq(X,v,rcond=None)[0]; return b,v-X@b
kd=lambda d:np.column_stack([(d.k*4+d.pr==j)*1. for j in range(1,24)]); B=lambda d,r=True:np.column_stack([d.front-30,d.ins,d.z-2.55]+([d.rise] if r else [])+[kd(d)])
b,e=res(E0,'aa',B(E0)); b0,_=res(E0,'aa',B(E0,False)); print('  climb: an inch of place %.3f, a foot inside %.2f, a foot up %.2f, an inch of rise %.3f (without the rise: %.3f %.2f %.2f); left sd %.2f, 10 to 90 over 2.56 %.2f'%(*b[:4],*b0[:3],e.std(),(np.quantile(e,.9)-np.quantile(e,.1))/2.563))
b,_=res(E0,'aa',np.column_stack([B(E0),*steps(E0.rise.values,[-30,-8,0,6,11,15,30])])) ; 
G=lambda d:np.column_stack([base(d),S(d.rise.values,10),kd(d)])
for lab,d in (('all fair',E0),('hard, launch -5 to 25',E0[(E0.launch_speed>=88)&E0.launch_angle.between(-5,25)])):
    d=d[d.groupby('id').v.transform('size')>=20]; _,ea=res(d,'aa',G(d)); _,ed=res(d,'ad',G(d)); _,ep=res(d,'p',G(d)); _,el=res(d,'launch_angle',G(d)); X=np.column_stack([ed,el]); k1=np.linalg.lstsq(X,ea,rcond=None)[0]; ivn=(ea*ep).mean(); 
    pl=ep-el*(ep@el)/(el@el); al=ea-el*(ea@el)/(el@el); dl=ed-el*(ed@el)/(el@el)
    print('  %-24s n %d: climb a degree of direction read %.3f (launch held %.3f), r %.2f | by the ball: climb with its spray %.3f, direction with its spray %.3f, so climb a REAL degree %.2f (launch held) | camera share check: direction real %.2f of what is read'%(lab,len(d),(ea@ed)/(ed@ed),k1[0],np.corrcoef(ea,ed)[0,1],al@pl/(pl@pl),dl@pl/(pl@pl),(al@pl)/(dl@pl),(dl@pl)/(dl@dl)/1.13))
