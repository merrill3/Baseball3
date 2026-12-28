# 7b2h3 (563): writes arms/NAME.json, each g3 with these words in BALL.ground.   python3 -I mk.py NAME '{"rim":1,...}' ..
import json,sys,os; H=os.path.dirname(os.path.abspath(__file__)); g=json.load(open(H+'/arms/g3.json'))
for n,w in zip(sys.argv[1::2],sys.argv[2::2]): a=dict(g); a['BALL.ground']={**g['BALL.ground'],**json.loads(w)}; json.dump(a,open(H+'/arms/%s.json'%n,'w'))
