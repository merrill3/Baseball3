# 7b2o: wild pitches and passed balls a season in the game as it is (off) and in hbf, same seeds; to see whose the excess is.
# Written after out/beside.txt was seen. python3 -I offwp.py > out/offwp.txt
import json,collections
from concurrent.futures import ProcessPoolExecutor as P
def c(a):
    n=collections.Counter()
    for l in open('/root/w/r637/%s-%d.ev'%a):
        if l.startswith('{"k":"g"'):
            n['g']+=1; n.update(e['e'] for e in json.loads(l)['log'] if e['e'] in('wp','pb'))
    return a,n
if __name__=='__main__':
    with P(4) as p:
        for a,n in p.map(c,[(x,s) for x in('off','hbf') for s in(623,624,625,626)]): print(*a,dict(n))
