# 7b2f58 (748): a look chosen AFTER the rows: Savant's distance runs past the man (pitcher 86 ft, holding first baseman 113), so the catch is moved in along its line.   python3 -I -B -W ignore place58.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib58 import *
m=load(); T=tell('place.txt')
for cut in (0,15,25,35):
    z=m.copy(); u=np.maximum(z.ft.fillna(z.ft.median())-cut,40)/z.ft.fillna(z.ft.median()); z['x']*=u; z['yy']*=u; z=geo(z); p,I=fit(z); J=judge(z); k=[((100*ours(d,p,c_).mean()-sh(d,c_)[0])/sh(d,c_)[1]) for _,d,c_ in J[:14]]
    T('in by %d ft: spread read %s (near %.0f far %.0f) | sd %.2f W %.2f b %.2f g %.2f f %.2f | rows 1 to 14 %s | count %.0f | past two of MLB\'s own errors %d, past three %d'%((cut,I['read'],I['near'],I['far'])+p+(' '.join('%.0f'%(100*ours(d,p,c_).mean()) for _,d,c_ in J[:14]),ours(z,p,'any').sum()/3,sum(abs(x)>2 for x in k),sum(abs(x)>3 for x in k))))
