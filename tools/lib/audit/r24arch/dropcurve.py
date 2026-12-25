# One curve for all types from dropsee.py's forty points: feet lower swings centre = a (1 - exp(-drop/b)); fitted on one year, read on the other (state.md 509e).   python3 dropcurve.py
import re,os,numpy as np; from scipy.optimize import curve_fit; H=os.path.dirname(os.path.abspath(__file__)); T='FF SI FC SL ST CU CH FS'.split(); D={}
for Y in(2025,2026):
    D[Y]=np.array([[float(x) for x in re.findall(r'(-?\d\.\d+)',l.split('|')[0])] for l in open(H+'/out/dropsee-%d.txt'%Y) if l[3:5] in T]).reshape(8,5,2)
g=lambda f,a,b:a*(1-np.exp(-f/b))
for Y,O in((2025,2026),(2026,2025)):
    p,_=curve_fit(g,D[Y][...,0].ravel(),D[Y][...,1].ravel(),(1,.6)); e=D[O][...,1]-g(D[O][...,0],*p); n=D[O][...,1]-D[Y][...,1].mean(1)[:,None]
    print('fitted %d: a %.2f b %.2f | read on %d, 40 cells: average miss %.3f ft, worst %.2f | one number a type instead (8 numbers) %.3f, worst %.2f | by type'%(Y,*p,O,abs(e).mean(),e.flat[abs(e).argmax()],abs(n).mean(),n.flat[abs(n).argmax()]),' '.join('%s %+.2f'%(t,x) for t,x in zip(T,e.mean(1))))
