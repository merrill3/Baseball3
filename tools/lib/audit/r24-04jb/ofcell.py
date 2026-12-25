# A cell with the corner outfielders turned DEG toward center and DEEP feet deeper, and every outfielder's read later by READ seconds.   python3 ofcell.py ARM.json DEG DEEP READ [KEY=VALUE ..]
import json,sys; a=json.load(open(sys.argv[1])); d,q,r=map(float,sys.argv[2:5]); o={}
def turn(m):
    m=json.loads(json.dumps(m))
    for b in m: m[b]['LF'][1]=round(m[b]['LF'][1]+d,2); m[b]['RF'][1]=round(m[b]['RF'][1]-d,2); [m[b][k].__setitem__(0,round(m[b][k][0]+q,1)) for k in('LF','CF','RF')]
    return m
o['BALL.spots']=turn(a['BALL.spots']); o['BALL.spotsOn']={k:turn(m) for k,m in a['BALL.spotsOn'].items()}
for k in('LF','CF','RF'): o['POS.%s.0'%k]=round(a['POS.%s.0'%k]+r,3)
for x in sys.argv[5:]: k,_,v=x.partition('='); o[k]=json.loads(v)
print(json.dumps(o))
