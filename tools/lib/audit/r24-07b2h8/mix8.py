# 7b2h8, part 6: a falling share against one middle share with a spread, on hits by landing speed (chops under -30 at 70 ft/s down and up; F's men, no push): 2024's fit, all years' misses.   python3 -I -W ignore mix8.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib8 import *; from scipy.optimize import minimize; from scipy.interpolate import PchipInterpolator as Pc
H=((.25,'H25'),(.33,'F'),(.37,'H37'),(.41,'H41'),(.45,'H45'),(.50,'H50'),(.55,'H55'),(.60,'H60'),(.66,'H66')); down=lambda d:np.sqrt((d.ev*22/15*np.sin(np.radians(d.la)))**2+2*32.17*2.28); B=((55,70),(70,80),(80,90),(90,100),(100,140)); M=real(); M['dn']=down(M); es=[e for e,_ in H]; D=[toss(n+'-v') for _,n in H]
for d in D: d['dn']=down(d)
f=lambda d,y,b:d.hit[d.y.isin(y)&(d.dn>=b[0])&(d.dn<b[1])]; mid=[M.dn[(M.dn>=b[0])&(M.dn<b[1])].mean() for b in B]; g=np.linspace(-2.5,2.5,41); w=np.exp(-g*g/2); w/=w.sum()
def curve(y): return [Pc(es,[f(d,y,b).mean() for d in D]) for b in B]
def pred(C,p,kind):
    mu,s,k=(p[0],0,p[1]) if kind=='line' else (p[0],abs(p[1]),0) if kind=='spread' else (p[0],abs(p[1]),p[2])
    return np.array([(w*c(np.clip(mu-k*(v-80)+s*g,.25,.66))).sum() for c,v in zip(C,mid)])
def mlb(y): x=[f(M,y,b) for b in B]; return np.array([v.mean() for v in x]),np.array([v.std()/np.sqrt(len(v)) for v in x])
K={y:curve((y,)) for y in YS}
print('landing speed bands 55-70 70-80 80-90 90-100 100 up, ft/s; middles',f0(mid)); print('ours by share kept '+' '.join('%.2f'%e for e in es)); [print('  %d-%d: %s'%(*b,f0([100*float(c(e)) for e in es],'%4.1f'))) for b,c in zip(B,curve(YS))]
P={}
for kind,x0 in (('line',[.45,.0025]),('spread',[.36,.08])):
    m,e=mlb((2024,)); o=lambda p:(((pred(K[2024],p,kind)-m)/e)**2).sum(); r=min((minimize(o,np.array(x0)*k,method='Nelder-Mead') for k in (.9,1,1.1)),key=lambda r:r.fun); P[kind]=r.x; print('\n%s, fitted on 2024: %s'%({'line':'FALLING SHARE (at 80 ft/s, less a ft/s)','spread':'ONE SHARE WITH A SPREAD (middle, sd)'}[kind],np.round(r.x,4)))
    for y in YS: m,e=mlb((y,)); q=pred(K[y],r.x,kind); print('   %d MLB %s | form %s | misses squared over errors %.1f of 5 bands'%(y,f0(100*m,'%4.1f'),f0(100*q,'%4.1f'),(((q-m)/e)**2).sum()))
m,e=mlb((2024,)); q=min((((pred(K[2024],[u,0],'spread')-m)/e)**2).sum() for u in np.arange(.26,.6,.005)); print('\none share, no spread, best on 2024: misses squared %.1f'%q)
