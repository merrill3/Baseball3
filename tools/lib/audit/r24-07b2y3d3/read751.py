# 7b2y3d3 (751): 747's read747.py with y8 in y7's place, y7 beside it as a sixth arm, and the guard with the failed feed's whole chance (feedUp: the mark before its first draw).   python3 -I -W ignore read751.py > out/read751.txt   (after play751.sh hit y8 y7 joined3 y8n joined3n y8f)
import os; H2=os.path.dirname(os.path.abspath(__file__)); g=H2+'/../r24-07b2y3d2/read747.py'; u=open(g).read(); a="__file__=f; exec("; assert u.count(a)==1
u=u.replace(a,"""
t=t.replace('y7','y8').replace('r747','r751').replace('r24-07b2y3d2/arms','r24-07b2y3d3/arms'); put("'joined3n','y8f')","'joined3n','y8f','y7')"); put("(('y8','joined3'),","(('y8','y7'),('y8','joined3'),"); put("'catch','feed','dropOut','dropIn']; GD","'catch','feedUp','dropOut','dropIn']; GD"); put("x[1],x[2]) for k,x in zip(SI,v)","x[1],x[2]) for k,x in zip(SI,v)")
"""+a); __file__=g; exec(compile(u,g,'exec'))
