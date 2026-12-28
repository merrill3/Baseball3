# 7b2f6d (579): our infielders in Savant's own terms: its distance for the fielder (1 ft steps) and its side (In, Back, Lateral-3B, Lateral-1B), low balls 85 mph up, nothing on the 15 ft cells but the learning of the sides.   python3 -W ignore own.py ARM-3 [YEARS=2026]
from lib66 import *; import lib43
CUT=(72.5,117.5)   # degrees off his line home: under the first "In", over the second "Back"; learned on MLB's own low balls 25 ft up (89 of 100 named as Savant does; the cells' blur is most of the rest)
SG=dict(zip((5,6,4,3),(('Lateral-1B','hole','Lateral-3B','line'),('Lateral-3B','hole','Lateral-1B','middle'),('Lateral-3B','middle','Lateral-1B','first'),('Lateral-3B','hole','Lateral-1B','line'))))
def geo(d,sx,sy,ix,iy):
    d=d.copy(); u=np.degrees(np.arctan2(ix-sx,iy-sy))-np.degrees(np.arctan2(-sx,-sy)); u=(u+180)%360-180; d['ft']=np.hypot(ix-sx,iy-sy); d['u']=u; d['way']=np.where(np.abs(u)<=CUT[0],'In',np.where(np.abs(u)>=CUT[1],'Back',np.where(u<0,'Lateral-1B','Lateral-3B'))); d['ds']=np.degrees(np.arctan2(sx,sy)); d['deep']=np.hypot(sx,sy); d['X']=[None]*0 or 0; d['sx_'],d['sy_'],d['ix_'],d['iy_']=sx,sy,ix,iy; return d
def oursown(n,y=YR,near=False,o=None):   # ours exactly where they stood and met it; a ball through charged by Savant's shares for its direction (as the gate does), or to whoever came nearest; the pitcher's and catcher's balls left out
    o=toss(n,y) if o is None else o; a=o[(o.la<10)&(o.r>=2)&(o.r<=5)&(o.who>=2)].copy(); a['pos']=(a.r+1).astype(int); a['w']=1.; g=np.degrees(np.arctan2(a.ix,a.iy)).values; sx,sy,ix,iy=(a[c].values.copy() for c in ('sx','sy','ix','iy'))
    if not near:
        t=a.thru.values; r=np.random.default_rng(6); C=charge(); u=r.random(len(a)); P=3+(u[:,None]>C[ck(a.R,g,a.ev)]).sum(1).clip(0,3); P=np.where(t,P,a.pos).astype(int); a['pos']=P; s=a[['x3','y3','x4','y4','x5','y5','x6','y6']].values; j=np.arange(len(a)); X,Y=s[j,2*(P-3)],s[j,2*(P-3)+1]; d=np.hypot(X,Y); sx,sy=np.where(t,X,sx),np.where(t,Y,sy); ix=np.where(t,d*np.sin(np.radians(g)),ix); iy=np.where(t,d*np.cos(np.radians(g)),iy)
    return geo(a,sx,sy,ix,iy)
def mlbown(y=YR): m=mlbplays(y); return m
FT=((0,5),(5,10),(10,15),(15,20),(20,30)); MP=((85,98),(98,130)); Rn=np.random.default_rng(3)
def err(x):   # the error of MLB's rate, by fielders drawn again
    ids=x.id.values; un,k=np.unique(ids,return_inverse=True); s=np.bincount(k,x.out*x.w); w=np.bincount(k,x.w); v=[(lambda q:s[q].sum()/w[q].sum())(Rn.integers(0,len(un),len(un))) for _ in range(150)]; return 100*np.std(v)
def rate(m,g): return ('%3.0f %3.0f %+3.0f (%.0f) %4d'%(100*wm(m.out,m.w),100*g.out.mean(),100*g.out.mean()-100*wm(m.out,m.w),err(m),len(m))) if len(m)>=40 and len(g)>=40 else '         .         '
if __name__=='__main__':
    m=mlbown(); G={'by direction':oursown(ARM[0]),'to the nearest':oursown(ARM[0],near=True)}; m['out']=m.out.astype(float)
    for p in (5,6,4):
        L=((SG[p][0],SG[p][1]),(SG[p][2],SG[p][3]),('In','in'))
        for e in MP:
            for t,g in G.items():
                print('\n%s %s %d to %d mph, our balls through charged %s | outs of 100: MLB, ours, ours less MLB (error, MLB by fielders), MLB plays; feet for the fielder 0-5, 5-10, 10-15, 15-20, 20-30, all'%(YR,PN[p],*e,t))
                for w,n in L:
                    a=m[(m.pos==p)&(m.way==w)&(m.ev>=e[0])&(m.ev<e[1])]; b=g[(g.pos==p)&(g.way==w)&(g.ev>=e[0])&(g.ev<e[1])]
                    print('  %-7s'%n,' | '.join(rate(a[(a.ft>=l)&(a.ft<h)],b[(b.ft>=l)&(b.ft<h)]) for l,h in FT+((0,99),)))
        a,b,c=m[(m.pos==p)&(m.ev>=85)],G['by direction'],G['to the nearest']; b=b[(b.pos==p)&(b.ev>=85)&(b.way!='Back')]; c=c[(c.pos==p)&(c.ev>=85)&(c.way!='Back')]
        print('\n%s %s, 85 up: his distance, 10 25 50 75 90 | share of his balls by side'%(YR,PN[p]))
        for R in ('all',True,False):
            for w,n in L+(('*','every side'),):
                k=lambda d:d[((d.way==w)|(w=='*'))&((d.R==R)|(R=='all'))]; A,B,C=k(a),k(b),k(c); f=lambda d,D:'%s (%2.0f)'%(f5(wq(d.ft,d.w,P5)),100*d.w.sum()/D.w.sum()); al=lambda D:D[(D.R==R)|(R=='all')]
                print('  %-4s %-11s MLB %s | ours, by direction %s | nearest %s'%({'all':'all',True:'v R',False:'v L'}[R],n,f(A,al(a)),f(B,al(b)),f(C,al(c))))
