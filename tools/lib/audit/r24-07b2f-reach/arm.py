# 7b2f (543): arms/NAME.json = arm i, the second baseman at MLB's spot, and these levers.   python3 arm.py NAME '{"lever": value ..}'   ("nospot":1 leaves him)
import json,sys; d=json.load(open('arms/i.json')); S={'BALL.spots.empty.R.2B':[152.9,6.5],'BALL.spots.first.R.2B':[148.8,6.5],'BALL.spots.other.R.2B':[146.3,6.3]}
x=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
if not x.pop('nospot',0): d.update(S)
d.update(x); json.dump(d,open('arms/%s.json'%sys.argv[1],'w'),indent=1)
