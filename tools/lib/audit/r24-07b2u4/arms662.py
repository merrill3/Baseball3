# 7b2u4: an arm file: hbfw2, the tables of `when` and the levers.   python3 -I arms662.py LEVERS.json OUT.json      (LEVERS: {when:{outs,score,score3,hand}, feet, luck, habit, green})
import sys,json,os; H=os.path.dirname(os.path.abspath(__file__)); a=json.load(open(H+'/../r24-07b2w/arms/hbfw2.json')); l=json.load(open(sys.argv[1]))
a.update({'CPU.steal.when':l['when'],'STEAL.feet':l['feet'],'STEAL.luck':l['luck'],'CPU.steal.habit':l['habit'],'CPU.steal.green':l['green']}); json.dump(a,open(sys.argv[2],'w'))
