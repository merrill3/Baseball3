# 7b2f2: an arm file: the base g plus these levers.   python3 -I arm.py OUT.json KEY=VALUE ..  (JSON values)
import json,sys,os; d=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2d/arms/g.json'))
for a in sys.argv[2:]: k,v=a.split('=',1); d[k]=json.loads(v)
json.dump(d,open(sys.argv[1],'w'),indent=1)
