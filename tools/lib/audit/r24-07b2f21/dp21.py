# 7b2f21 (690), part 2: double plays of 100 chances the four have (681's reader, the four in place of the pitcher).   python3 -I -W ignore dp21.py ARM ..   (from ../r24-07b2f17)
import numpy as np,pandas as pd,os,csv,glob,re,sys; AR=sys.argv[1:]; sys.argv=['x']+AR
exec(open('../r24-07b2f16/read16.py').read().split("def line")[0].split("import sys;")[1].split("\n",1)[1])
B=mlball(); B=B[B.h2f.notna()&(B.la<10)&B.on1&(B.outs<2)&B.man.between(3,6)]; print('double plays of 100 low balls the four touched first, man on first, under two out (error): MLB %.1f (%.1f) of %d'%cell(B,'dp'),{y:round(100*q.dp.mean(),1) for y,q in B.groupby('y')})
for a in AR:
    o=ours(a); o['dp']=(o.code==5)&(o.g==1); d=touch(o); d=d[d.man.between(3,6)&(d.bases.astype(int)%2==1)&(d.outs<2)]; print('  %-4s %.1f (%.1f) of %d'%(a,*cell(d,'dp')),{int(y):round(100*q.dp.mean(),1) for y,q in d.groupby('y')} if 'y' in d else '')
