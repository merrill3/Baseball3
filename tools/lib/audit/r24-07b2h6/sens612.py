# 612, 4: what each number of the flight moves, seconds and feet, by launch (MLB's own balls at 85 mph up).   python3 -W ignore sens612.py
from lib6 import *
d=draws(mlb().sample(30000,random_state=1).reset_index(drop=True),1); o=fly(d,'se',parks=1); B=((15,20),(20,25),(25,30),(30,35),(35,40),(40,45),(45,50),(50,60))
for n,l in (('drag +1 %',{'BALL.drag':1.01}),('lift -5 %',{'BALL.lift':.95}),('sat +10 %',{'BALL.bend.sat':1.1}),('W +10 %',{'BALL.bend.W':1.1}),('bend drag +5 %',{'BALL.bend.drag':1.05})):
    q=fly(d,'se',mul=l,parks=1); print('%-16s'%n,'seconds',T([(q.t-o.t)[(d.la0>=a)&(d.la0<b)].mean() for a,b in B],'%+6.3f'),'| feet',T([(q.r-o.r)[(d.la0>=a)&(d.la0<b)].mean() for a,b in B],'%+5.1f'))
