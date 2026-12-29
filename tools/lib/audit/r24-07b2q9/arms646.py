# 7b2q9: second3 and second3s: second2's and second2s's own files with the hand-off's sizes added, nothing else.   python3 -I arms646.py
import json,os; H=os.path.dirname(os.path.abspath(__file__))
for n,f,t in (('second3','second2',[-2.68,-.46,.15,.34,.01,-.03,-.25,-3.09,.06]),('second3s','second2s',[-1.50,-.86,.11,.32,.04,-.01,-.28,-1.74,.05])): a=json.load(open(H+'/../r24-07b2q7/arms/%s.json'%f)); a['BALL.second2'].update(clock=-1.15,turn=t); json.dump(a,open(H+'/arms/%s.json'%n,'w')); print(n,json.dumps(a['BALL.second2']))
