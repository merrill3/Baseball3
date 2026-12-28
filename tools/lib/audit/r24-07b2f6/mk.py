# 7b2f6 (567): an arm: g4 with BALL.way's words and changes.   python3 -I mk.py NAME 'way json' ['levers json']
import json,sys,os; H=os.path.dirname(os.path.abspath(__file__)); a=json.load(open(H+'/arms/g4.json')); w=json.loads(sys.argv[2]); x=json.loads(sys.argv[3]) if len(sys.argv)>3 else {}
if w: a['BALL.way']=w
a.update(x); json.dump(a,open(H+'/arms/%s.json'%sys.argv[1],'w'))
