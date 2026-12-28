# 7b2g4 part 1d: how near can ANY pattern of the bat come to a reading, if the ball then scatters by s degrees? Richardson-Lucy on 1 degree shares; what is left over, in 5 degree bins, beside luck's.   python3 -W ignore smooth.py
from dd import *; g=np.arange(-46.5,47,1.); M=mlb(); X=ours('g8a'); X['g']=gridded(X.land.values,X.R.values,X.ev.values); src=np.arange(-80,81,1.)
def near(v,s,it=600):
    v=v[abs(v)<47]; h=np.histogram(v,np.arange(-47,48,1.))[0].astype(float); K=np.exp(-.5*((g[:,None]-src[None])/s)**2)/s/2.5066; f=np.ones(len(src))*h.sum()/len(src)
    for _ in range(it): f*=(K.T@(h/(K@f+1e-9)))/(K.sum(0)+1e-9)
    p=K@f; return p*h.sum()/p.sum(),h
five=lambda p:1000*np.array([p[(g>a)&(g<a+5)].sum() for a in D5[:-1]])/p[abs(g)<45].sum(); rg=np.random.default_rng(1)
if __name__=='__main__':
    print('of 1,000 left over, against the nearest shape that scatter allows (luck on as many balls)')
    for R in (True,False):
        for l,v in (('MLB put right',sel(M,'low','85 up',R).land.values),('MLB written',sel(M,'low','85 up',R).written.values),('ours',sel(X,'low','85 up',R).land.values),('ours in cells',sel(X,'low','85 up',R).g.values)):
            o=[]
            for s in (3,4,5,6,7,8): p,h=near(v,s); k=[abs(five(rg.multinomial(int(h.sum()),p/p.sum()).astype(float))-five(p)).sum()/2 for _ in range(10)]; o.append('%d: %.0f (%.0f)'%(s,abs(five(p)-five(h)).sum()/2,np.mean(k)))
            print('  %-5s %-14s'%('right' if R else 'left',l),' | '.join(o))
        z=sel(M,'low','85 up',R).land.values; p,h=near(z,6); print('      MLB less its nearest at 6:',T(five(h)-five(p),'%+4.0f')); u=sel(X,'low','85 up',R).land.values; print('      ours less that nearest   :',T(H(u)-five(p),'%+4.0f'),'wrong place %.0f'%(abs(H(u)-five(p)).sum()/2)); print('      by year MLB less nearest :',' / '.join(T(H(sel(M[M.yr==y],'low','85 up',R).land)-five(near(sel(M[M.yr==y],'low','85 up',R).land.values,6)[0]),'%+4.0f') for y in (2024,2025,2026)))
