# 7b2q12: the candidate's arm, joined4 and BALL.home from out/numbers.json (fit756.py).   python3 -I arm756.py
import json,os; H=os.path.dirname(os.path.abspath(__file__)); n=json.load(open(H+'/out/numbers.json')); os.makedirs(H+'/arms',exist_ok=True)
json.dump({**json.load(open(H+'/../r24-07b2pt1/arms/joined4.json')),'BALL.home':{k:n[k] for k in ('plan','at','home','got')}},open(H+'/arms/home.json','w'))
