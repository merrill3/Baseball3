# 7b2f22 (691): the shares as played: the pitcher's, catcher's, first's and third's by steepness and speed, his by direction; feet picked up at -65 to -51.   python3 -I -W ignore read22.py ARM ..   (MLB with its years; error; then the arms)
import os,sys; H=os.path.dirname(os.path.abspath(sys.argv[0])); sys.path.insert(0,H+'/../r24-07b2f19'); from lib19 import *
M=mlb(); D=[(M.ev.values,M.la.values,M.man.values-1,M.x.values,M.yy.values,M.y.values,YRS)]
for a in sys.argv[1:]:
    o=ours(a); i=(o.inf>=0).values; D.append((o.ev.values,o.la.values,o.who.values,np.where(i,o.mx,o.ox),np.where(i,o.my,o.oy),o.y.values,SEEDS))
print('MLB (years; e) | '+' | '.join(a+' (e)' for a in sys.argv[1:]))
def line(nm,f):
    o=[]
    for d in D:
        h,k=f(*d[:5]); p=100*h[k].mean(); q=[100*h[k&(d[5]==y)].mean() for y in d[6]]; e=max(np.sqrt(p*(100-p)/k.sum()),np.std(q,ddof=1)/np.sqrt(len(q))); o.append('%.1f (%s%.1f)'%(p,' '.join('%.0f'%x for x in q)+'; ' if d is D[0] else '',e))
    print(' %-22s'%nm+' | '.join(o))
B=(('-66 up',-91,-65.5),('-65:-51',-65.5,-50.5),('-50:-36',-50.5,-35.5)); V=((40,50),(50,60),(60,70),(70,85))
for j,m in ((0,'P'),(1,'C'),(2,'1B'),(4,'3B')):
    for b,l,h in B:
        for u,v in V if j==0 else V[:3]: line('%s %s %d-%d'%(m,b,u,v),lambda e,a,w,x,y:(w==j,(w>=0)&(a>l)&(a<=h)&(e>=u)&(e<v)))
for n,u,v in (('<8',0,8),('8-20',8,20),('20+',20,99)): line('P soft chops, deg '+n,lambda e,a,w,x,y:(w==0,(w>=0)&(w<6)&(a<-15)&(e<75)&(np.abs(np.degrees(np.arctan2(x,y)))>=u)&(np.abs(np.degrees(np.arctan2(x,y)))<v)))
line('P hard, within 10 deg',lambda e,a,w,x,y:(w==0,(w>=0)&(a>=-15)&(e>=85)&(np.abs(np.degrees(np.arctan2(x,y)))<10)))
