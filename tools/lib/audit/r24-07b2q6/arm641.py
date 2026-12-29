# 7b2q6 part 4: the arm from hbfw.json and MLB's own sizes as read (out/read641.txt, all years; catcher as pitcher). Nothing fitted to an out.   python3 -I arm641.py
import json,os; H=os.path.dirname(os.path.abspath(__file__)); os.makedirs(H+'/arms',exist_ok=True); W=json.load(open(H+'/../r24-07b2w/arms/hbfw.json'))
p=lambda a:dict(P=a[0],C=a[0],**{'1B':a[1],'2B':a[2],'3B':a[3],'SS':a[4]})
json.dump({**W,'BALL.second':dict(dare=p([-1.68,-3.0,-2.81,1.51,-.24]),err=1.58,look=p([.12,.02,.02,.31,.34]),ask=.04,sd=.41)},open(H+'/arms/second.json','w'))
