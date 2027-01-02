# 7b2q13: the candidate's arm (plan759: joined4 and BALL.infieldIn from out/numbers.json) and the read beside it (nohold: with first and third the first baseman stands as with the bases loaded, by the same plan).   python3 -I arm759.py
import json,os,copy; H=os.path.dirname(os.path.abspath(__file__)); n=json.load(open(H+'/out/numbers.json')); os.makedirs(H+'/arms',exist_ok=True); J=json.load(open(H+'/../r24-07b2pt1/arms/joined4.json'))
json.dump({**J,'BALL.infieldIn':n},open(H+'/arms/plan759.json','w')); m=copy.deepcopy(n)
for c in (0,1,2):
    for h in 'RL': m['at']['corners'][c][h]['1B']=n['at']['loaded'][c][h]['1B']
json.dump({**J,'BALL.infieldIn':m},open(H+'/arms/nohold.json','w'))
