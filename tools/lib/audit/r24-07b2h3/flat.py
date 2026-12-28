# 7b2h3 (563): how flat the clocks are in the square's loss (at 95 ft/s) and the circle's: the stopwatch read against itself, five cells (error .03 s each); then the steep cell left out, ours less 1.98 s; and the clocks as first written.   python3 -W ignore flat.py
from lib63 import *
TG=np.array([1.875,1.77,1.62,1.725,1.51]); C_=np.array([.075,.0875,.1,.1125,.125,.1375,.15,.175]); Z=(0,.05,.075,.1,.125,.15,.2)
R=secs([dict(rim=1,loss=c,by=[95,9],**(dict(circle=[13,z]) if z else {})) for c in C_ for z in Z],'g').reshape(len(C_),len(Z),10)
for t,f,k in (('stopwatch, read against itself',lambda r:(((r[:5]-TG)/.03)**2).sum(),'%6.1f'),('steep cell, s',lambda r:r[5]-1.98,'%+6.2f'),('race as first written (one size of hands)',lambda r:score(r)[1],'%6.1f'),('stopwatch as first written',lambda r:score(r)[0],'%6.1f')):
    print(t+': loss down; the circle\'s across '+' '.join('%6.3f'%z for z in Z)); [print('   %.4f  '%c+' '.join(k%f(R[i,j]) for j in range(len(Z)))) for i,c in enumerate(C_)]
