# 7b2f56: 723's part2.py unchanged but for its frame (composites allowed) and its folder.   python3 -I -W ignore run56.py   (tables to AUD/r24-07b2f54/out, then copied to ours)
import os,sys,shutil; h=os.path.dirname(os.path.abspath(sys.argv[0])); sys.path.insert(0,h); from lib56 import *
p=AUD+'/r24-07b2f54/part2.py'; s=open(p).read(); a="ar=sys.argv[1:] or ARMS;"; assert s.count(a)==1; s=s.replace(a,"from lib56 import wrap; O=wrap(O); ar=['t16f','k75','P','Q','R'];"); sys.argv=[p]; g={'__name__':'__main__'}; exec(compile(s,p,'exec'),g)
g['F'].close(); g['G'].close()
for n,t in (('part2.txt','feet.txt'),('named2.txt','named.txt')): shutil.copy(AUD+'/r24-07b2f54/out/'+n,OUT6+t)
