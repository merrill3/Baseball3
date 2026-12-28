# 7b2f7 (624): the fitted numbers as the engine's words, on the bench's arm (Q0's other words) and on g8 with 621's pairs.   python3 -I arm7.py NAME "third short second later steps corrected"
import json,sys; n,co=sys.argv[1],[float(v) for v in sys.argv[2].split()]; from math import exp
q=json.load(open('/root/w/fit7.json'))["and third's foot aside"]; lo=lambda x:1/(1+exp(-x)); r=lambda x:round(x,3); H='/home/user/Baseball3/tools/lib/audit/'
def words(a):
    b=json.load(open(H+'r24-07b2f6/arms/Q0.json')); Q=b['BALL.quick']; Q.update(at1=r(exp(q['H5'])),fall=round(q['fall'],2),past=round(lo(q['P5']),2),edge=[r(lo(q['E0'])),r(exp(q['sc'])),r(q['at'])])
    A=b['BALL.after']; A['3B']=[r(-.1+q['L5']+co[0]),round(q['S5'],2)]; A['SS']=[r(q['L6']+co[1]),1.2]; A['2B']=[r(q['L4']+co[2]),1.2]
    W=b['BALL.way']; W['back']={'s':r(q['B6']),'k':round(exp(q['K5']),2),'ft':4,'of':['2B','3B','SS'],'by':{'3B':{'s':r(q['B5'])}}}
    a.update({'BALL.quick':Q,'BALL.after':A,'BALL.way':W}); return a
json.dump(words(json.load(open(H+'r24-07b2f6/arms/Q0.json'))),open('arms/%s.json'%n,'w'))
g=words(json.load(open(H+'r24-07b2r5i/arms/g8.json'))); g['BALL.spot.inf']={'P':[7.5,7.5],'1B':[6.5,3.5],'2B':[3.5,6],'3B':[10,5],'SS':[4,5.5]}; json.dump(g,open('arms/g8%s.json'%n,'w')); print(n,{k:g[k] for k in ('BALL.quick','BALL.after','BALL.way','BALL.spot.inf')})
