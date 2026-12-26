# An arm: S2 with some numbers changed.   python3 arm.py OUT.json miss.KEY=JSON place.own.KEY=JSON ..
import json,re,sys,os; d=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24-04b10h/arms/s2.json')))
for a in sys.argv[2:]:
    k,v=a.split('=',1); p=k.split('.'); o=d['PITCH.miss' if p[0]=='miss' else 'CPU.pitch.place']
    for x in p[1:-1]: o=o[x]
    o[p[-1]]=json.loads(re.sub(r"(?<!\d)\.(\d)",r"0.\1",v))
json.dump(d,open(sys.argv[1],'w'))
