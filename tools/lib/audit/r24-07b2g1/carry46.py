# 7b2g1 part 3: 7b2h's reading of carry by direction and its spread by launch (told.py base), on this step's seasons.   python3 -W ignore carry46.py "SEEDS" ARM
import sys,os; D=os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2h'; sys.path.insert(0,D); S,A=sys.argv[1].split(),sys.argv[2]; sys.argv=['told.py','base']; src=open(D+'/told.py').read(); assert src.count('/root/w/rec/i-')==2
exec(compile(src.replace('/root/w/rec/i-','/root/w/r2/%s-'%A).replace('seeds=(104,105,106,107)','seeds=(%s,)'%','.join(S)),'told','exec'))
