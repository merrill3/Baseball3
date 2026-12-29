# 7b2u2: an arm file: hbfw2 and the lever's tables.   python3 -I arms659.py WHEN.json OUT.json      ("one": every multiplier 1)
import sys,json,os; H=os.path.dirname(os.path.abspath(__file__)); a=json.load(open(H+'/../r24-07b2w/arms/hbfw2.json'))
w=dict(outs=[[1]*3]*2,score=[[1]*7]*2,hand=[[1]*2]*2) if sys.argv[1]=='one' else json.load(open(sys.argv[1]))
a['CPU.steal.when']=w; json.dump(a,open(sys.argv[2],'w'))
