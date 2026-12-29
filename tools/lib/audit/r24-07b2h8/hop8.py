# 7b2h8, part 4: the first bounce by the rule's own arithmetic: one ball by hand, and MLB's chops (the bat's spin; landing speeds without air): how often the cap bites, and forward speed after.   python3 -I -W ignore hop8.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib8 import *; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2h5a'); import bat
R=.121; UP=1.33; K=np.pi/30*R
def rows(vr,vh,rim):   # name: (forward after, spin's rim after, cap bites)
    slip=vr-rim; grip=np.sign(slip)*np.minimum(2/7*abs(slip),1.07*UP*vh); out={}
    base=.1125*(vr/95)**2+.1
    for n,l,cap,push in (("the bat's spin, today's bounce",base,1,1),('no push',base,1,0),("sheet's 11 mm",np.maximum(base,.212),1,1),("sheet's 17 mm",np.maximum(base,.328),1,1),('11 mm, cap off',np.maximum(base,.212),0,1),('17 mm, cap off',np.maximum(base,.328),0,1)):
        g=np.where(slip<0,push*grip,grip); L=l*UP*vh; c=np.abs(vr)/2; on=vr-g-(np.minimum(L,c) if cap else L); sp=rim+2.5*g; out[n]=(on,np.where((on>=0)&(sp>on),on,sp),L>c if cap else L*0>1)
    for mm in (0,11,17,22):
        k=mm/304.8/R*UP*vh; w=2/7*slip+5/7*k; f=np.sign(w)*np.minimum(abs(w),1.07*UP*vh); out['Cross, %d mm'%mm]=(vr-f,rim+2.5*f-2.5*k,abs(w)>1.07*UP*vh)
    return out
a=rows(*[np.array([x]) for x in (44.,77.,114.)]); print('ONE BALL (60 mph at -60, 9,000 rpm; lands 44 forward, 77 down, skin 114 ft/s): forward after; skin after; cap bites'); [print('   %-32s %5.1f %6.1f %s'%(n,v[0][0],v[1][0],'cap' if v[2][0] else '')) for n,v in a.items()]
m=real(); w=m.ev*22/15; L=np.radians(m.la); vr=(w*np.cos(L)).values; vh=np.sqrt((w*np.sin(L))**2+2*32.17*2.1).values
aa=m.aa.values; q=bat.solve(pd.DataFrame(dict(launch_angle=m.la.values,launch_speed=m.ev.values,pv=83.,fall=6.5,attack_angle=aa,bat_speed=71.,back=-1374/bat.RPM))); rim=q.rpm.values*K
print('\nMLB\'S CHOPS, 2024 to 2026: landing forward, down, skin; then forward after the first bounce less before, middle (10th 90th) by speed 30-50 50-60 60-70 70-95; the cap bites, of 100')
for lo in (-30,-45):
    g=(m.la<lo).values; B=[g&m.band.isin(b).values for b in ((0,1),(2,),(3,),(4,5))]; print('under %d: forward %s | down %s | skin %s'%(lo,*(f0([np.median(x[b]) for b in B]) for x in (vr,vh,rim))))
    for n,v in rows(vr,vh,rim).items(): d=v[0]-vr; print('   %-32s %s | %s'%(n,'  '.join('%+4.0f (%+.0f %+.0f)'%tuple(np.percentile(d[b],[50,10,90])) for b in B),f0([100*v[2][b].mean() for b in B])))
