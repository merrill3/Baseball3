# Where the strikeouts sit: called and swinging a batter; and the strikeouts and walks when one part of ours is swapped for MLB's, count by count.   python3 ks.py CACHE NAME=DIR,.. ..
from eyes import *
def parts(d):
    ev=d.events.fillna('').str.strip(); h=(ev=='hit_by_pitch').values; sw=d.sw.values>0; m=d.miss.values|((sw)&(ev.str.startswith('strikeout')).values); X=sw&~m&(ev!='').values&~ev.str.startswith('strikeout').values; F=sw&~m&~X; C=d.cs.values>0; B=~sw&~C&~h; c=(d.b*3+d.s).values; n=np.bincount(c,minlength=12); f=lambda y:np.bincount(c,y.astype(float),12); s=f(sw)
    pa=(ev!='')&(ev!='truncated_pa'); k=ev.str.startswith('strikeout'); return dict(swing=s/n,called=f(C)/(n-s),hit=f(h)/(n-s),miss=f(m)/s,foul=f(F)/(s-f(m))),(100*(k&(d.cs>0)).sum()/pa.sum(),100*(k&~(d.cs>0)).sum()/pa.sum(),100*(ev=='walk').sum()/pa.sum())
def walk(p):
    v={0:1.}; K=W=0
    for i in range(4):
        for j in range(3):
            c=i*3+j; a=v.get(c,0); s=p['swing'][c]; S=s*p['miss'][c]; F=s*(1-p['miss'][c])*p['foul'][c]; C=(1-s)*p['called'][c]; B=(1-s)*(1-p['called'][c]-p['hit'][c]); x=a/(1-F) if j==2 else a; k=C+S+(F if j<2 else 0)
            if j<2: v[c+1]=v.get(c+1,0)+x*k
            else: K+=x*(C+S)
            if i<3: v[c+3]=v.get(c+3,0)+x*B
            else: W+=x*B
    return 100*K,100*W
D=load(sys.argv[1]); M,r=parts(D); print('MLB strikeouts looking %.2f swinging %.2f walks %.2f | by year, all and walks:'%r,' '.join('%d %.1f %.2f'%(y,q[0]+q[1],q[2]) for y in (2024,2025,2026) for q in [parts(D[D.y==y])[1]]),'| summed %.2f %.2f'%walk(M))
for a in sys.argv[2:]:
    n,x=a.split('='); O,r=parts(load(x)); print(n,'strikeouts looking %.2f swinging %.2f walks %.2f'%r,'| summed %.2f %.2f |'%walk(O),'with MLB\'s:',' '.join('%s %.2f %.2f;'%(k,*walk({**O,k:M[k]})) for k in M)); print('   miss a swing by strikes, MLB/ours:',' '.join('%d %.1f/%.1f'%(j,100*np.mean(M['miss'][j::3]),100*np.mean(O['miss'][j::3])) for j in range(3)),'fouls a contact:',' '.join('%d %.1f/%.1f'%(j,100*np.mean(M['foul'][j::3]),100*np.mean(O['foul'][j::3])) for j in range(3)))
