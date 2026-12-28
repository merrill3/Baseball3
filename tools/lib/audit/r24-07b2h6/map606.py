# 606, 5: 545's carry map on its own script (MLB's balls flown again with the draws, the base's flight), outs read 5 ft up as 545 did and at the ground, by year; and with launch cut down.   python3 -W ignore map606.py   (h.pkl from r24-07b2h/prep.py; parks.json from js/)
import sys,re; A='/home/user/Baseball3/tools/lib/audit/r24-07b2h/'; sys.path.insert(0,A); src=open(A+'lib7h.py').read(); exec(src.replace('cache=True','cache=False')); import io,contextlib
K54=dict(Q0,by=.0938,a=.3048,k=.54,m=1.704,bdrag=.6011,u0=10.67,W=31.72,lift=.002752); m0=open(A+'map.py').read(); i0=m0.index('def shape') if 'def shape' in m0 else -1
G5=read; GG=lambda o,out,sgl:(o[:,R_],np.where(sgl,o[:,DP],o[:,DIR])); again0=again; CUT=src[src.index('def again'):src.index('def wq')].replace('g.uniform(-.5,.5,len(x))','g.uniform(0,1,len(x))').replace('def again','def againcut'); exec(CUT)
sh=(lambda A:A-A[:,4:5])
for Y in ((2024,),(2025,),(2024,2025),(2026,),(2024,2025,2026)):
    d=mlb(Y)
    for qn,q in (('base',Q0),('k54',K54)):
        for n,rd,ag in (('5 ft (545)',G5,again0),('ground',GG,again0),('ground, cut down',GG,againcut)):
            globals()['read']=rd; globals()['read']=rd; e=ag(d,q); o=[]
            for lab,f in (('95',lambda x:(x.ev>=95)&(x.ev<101)),('88',lambda x:(x.ev>=88)&(x.ev<95)),('101',lambda x:x.ev>=101),('95 left',lambda x:(x.ev>=95)&(x.ev<101)&~x.R),('101 left',lambda x:(x.ev>=101)&~x.R)):
                a,b=table(d,mask=f(d)),table(e,mask=f(e)); N=np.minimum(a[:,:,4],b[:,:,4]); r,mx=off(sh(b[:,:,1]),sh(a[:,:,1]),N); c=b[:,4,1]-a[:,4,1]; w=[np.nansum((b[i,:,2]-b[i,:,0])*np.nan_to_num(a[i,:,4]))/np.nansum(a[i,:,4]*np.isfinite(b[i,:,2])) for i in range(7)]; o.append((lab,r,mx,c,w))
            print('%-10s %-5s %-17s shape '%('-'.join(str(y)[2:] for y in Y),qn,n)+', '.join('%s %.1f (%.0f)'%(l,r,x) for l,r,x,*_ in o)+' | to center, 95 to 101:'+''.join('%6.1f'%v for v in o[0][3])+' | width'+''.join('%4.0f'%v for v in o[0][4]),flush=True)
