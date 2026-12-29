# 7b2h8: the arms: the working arm (../r24-07b2w/arms/hbfw.json) with one BALL.way each.   python3 -I mkarms.py
import json,os; H=os.path.dirname(os.path.abspath(__file__)); W=json.load(open(H+'/../r24-07b2w/arms/hbfw.json')); bat=[2/7,71,83,6.5,1374]; mm=lambda x:x/304.8
A=dict(w0={},wB={},wN=dict(push=0),w11=dict(dent=.212),w17=dict(dent=.328),w45=dict(rise=[-30,.45]),w45N=dict(rise=[-30,.45],push=0),w60=dict(rise=[-30,.598]),w60N=dict(rise=[-30,.598],push=0),
 u11=dict(dent=.212,nocap=True),u17=dict(dent=.328,nocap=True),c11=dict(ahead=mm(11),over=13),c17=dict(ahead=mm(17),over=13),a11=dict(ahead=mm(11),over=400),a17=dict(ahead=mm(17),over=400),c0=dict(ahead=0,over=13))
for n,w in A.items():
    if n!='w0': w['bat']=bat
    json.dump(dict(W,**{'BALL.way':w}),open(H+'/arms/%s.json'%n,'w'))
# part 5: under "no push" (wN), one man, one thing at a time: his first step later, his legs slower, longer between having it and letting go
for p in 'CP':
    for w,V in (('late',(.2,.4,.6,.8,1.)),('pace',(.9,.8,.7,.6,.5)),('pick',(.2,.4,.6,.8,1.))):
        for v in V: json.dump(dict(W,**{'BALL.way':dict(bat=bat,push=0,man={p:{w:v}})}),open(H+'/arms/N%s%s%d.json'%(p,w,round(10*v)),'w'))
