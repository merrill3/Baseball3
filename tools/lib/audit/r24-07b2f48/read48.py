# 7b2f48 (717): part 1, every row: MLB (years), today's game, t14, each with its error and errors off; tables to out/, rows past two to the screen.   python3 -I -W ignore read48.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib48 import *
M,Z,T=T48('MLB'),T48('none'),T48('t14'); off=lambda a:(a['lv']-M['lv'])/np.hypot(a['er'],M['er']); z0,z1=off(Z),off(T); yy=lambda v:' '.join('%.1f'%x for x in v); out=open(H_+'/out/rows.txt','w')
print('row | MLB (2024 2025 2026) error, out of | today, error, errors off | t14 (631 to 634) error, errors off; * past two, ** past three',file=out)
for i,n in enumerate(M['n']):
    st=lambda z:'%+.1f%s'%(z,'**' if abs(z)>3 else '*' if abs(z)>2 else ''); s='%s %-38s | %.1f (%s) %.2f n %d | %.1f %.2f %s | %.1f (%s) %.2f %s'%(M['g'][i],n,M['lv'][i],yy(M['yv'][i]),M['er'][i],M['N'][i],Z['lv'][i],Z['er'][i],st(z0[i]),T['lv'][i],yy(T['yv'][i]),T['er'][i],st(z1[i])); print(s,file=out)
    if abs(z1[i])>2: print('%s %-34s MLB %.1f today %.1f %s t14 %.1f %s'%(M['g'][i],n,M['lv'][i],Z['lv'][i],st(z0[i]),T['lv'][i],st(z1[i])))
for g in 'ABCDEF': q=M['g']==g; print(g,'rows %d | past two, past three: today %d %d, t14 %d %d | mean squared errors off: today %.1f, t14 %.1f'%(q.sum(),(abs(z0[q])>2).sum(),(abs(z0[q])>3).sum(),(abs(z1[q])>2).sum(),(abs(z1[q])>3).sum(),(z0[q]**2).mean(),(z1[q]**2).mean()))
