# an arm: g8 with words set.   python3 arm.py NAME WORD=VALUE ..   (`WORD=file:key` takes a JSON file)
import json,sys; d=json.load(open('../r24-07b2r5i/arms/g8.json'))
for a in sys.argv[2:]: k,v=a.split('=',1); d[k]=json.load(open(v[5:])) if v.startswith('file:') else json.loads(v)
json.dump(d,open('arms/%s.json'%sys.argv[1],'w'))
