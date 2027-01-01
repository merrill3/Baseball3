# 7b2y3c (736): arms/y4.json = joined2 plus ERR.catch and ERR.drop; y4n its null copy (BALL.nil); yc and yd with one of the two.   python3 -I arm736.py
# catch: of outs by a throw and misses, r24-07b2y/out/part2a.txt F; third, r24-07b2y2/out/ends650.txt (5 missed, 262 outs); thin groups joined as plan.md says. drop: out/shares736.txt, fair only.
import json,os; H=os.path.dirname(os.path.abspath(__file__)); P=H+'/../r24-07b2pt1/arms/'; r=lambda a,b:round(a/b,5)
C={'1':{'P':r(80,7026),'1B':r(79,74148),'2B':r(80,7026)},'2':{'2B':r(40,9535),'SS':r(33,6228)},'3':r(17,590),'4':r(17,590)}
D={'far':80,'out':[.00141,.00764],'inf':{'line':.00762,'fly':.0048,'popup':.00399}}
for n,b,x in (('y4','joined2',{'ERR.catch':C,'ERR.drop':D}),('y4n','joined2n',{'ERR.catch':C,'ERR.drop':D})):
    a=json.load(open(P+b+'.json')); a.update(x); json.dump(a,open(H+'/arms/%s.json'%n,'w'))
print(json.dumps(C),json.dumps(D))
