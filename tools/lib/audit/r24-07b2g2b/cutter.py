# 7b2g2b 3b: the kinds by hand: MLB's place from the body left by the line (front, inside, height, hand), and squared up at the same side, height and place met, ours (mC) less MLB; near center only beside.   PLACE=1 python3 -W ignore cutter.py NAME
import sys,os; HB_=os.path.dirname(os.path.abspath(__file__)); ARG_=['x','odd',sys.argv[1]]; s_=open(HB_+'/read2.py').read().split("print('##'")[0].replace("sys.argv,ARG_=['x'],list(sys.argv)","sys.argv=['x']"); exec(compile(s_,HB_+'/read2.py','exec'))
x=fair(bench(json.load(open(HB_+'/out/fit-%s.json'%ARG_[2])),'r')); f=np.radians(m.ad); m['al']=m.off*np.cos(f)+m.front*np.sin(f); k=lambda y:np.digitize(y.ins,S2)*1000+np.digitize(y.z,H2)*100+np.digitize(y.front,[23,30,37])
z=m[m.al.between(5,65)&m.front.between(5,60)]; X=np.c_[np.ones(len(z)),z.front-30,z.ins,z.z-2.4,z.pr==1,z.pr==2,z.pr==3].astype(float); r=z.al-X@np.linalg.lstsq(X,z.al,rcond=None)[0]
for l,sel in (('same hand',(0,2)),('other hand',(1,3))):
    print(l); print('  MLB place left, in',T([r[(z.t==t)&z.pr.isin(sel)].mean() for t in range(8)],'%+.2f'),'spread',T([r[(z.t==t)&z.pr.isin(sel)].std() for t in range(8)],'%.2f')); 
    for nm,c in (('all',lambda y:y.kp==y.kp),('near center',lambda y:(y.la-y.aa).between(-5,15))):
        o=[]
        for t in range(8):
            a,b=[y[(y.t==t)&y.pr.isin(sel)&c(y)] for y in (m,x)]; A,B=[(y.kp>=.8).groupby(k(y)).agg(['mean','size']) for y in (a,b)]; j=A.join(B,lsuffix='m').dropna(); j=j[(j.sizem>=10)&(j['size']>=10)]; o.append(100*np.average(j['mean']-j['meanm'],weights=j.sizem) if len(j) else np.nan)
        print('  squared up less, %-12s'%nm,T(o,'%+.1f'),'fair',T([((m.t==t)&m.pr.isin(sel)&c(m)).sum() for t in range(8)],'%d'))
