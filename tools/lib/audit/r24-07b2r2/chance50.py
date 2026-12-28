# 7b2r2 (550): steals, the luck taken out: each time the lead runner is asked, the game's own chance that he goes (rec50.js), summed.   python3 chance50.py DIR "SEEDS" ARM ..
import json,sys
D,S=sys.argv[1],sys.argv[2].split()
for a in sys.argv[3:]:
    J=[json.load(open('%s/%s-%s.steal'%(D,a,s))) for s in S]; f=lambda k,b:sum(j[k][b] for j in J)
    print(a,' | '.join('off %s: asked %d, goes %.2f of 1,000, his speed %.2f, two out %.1f of 100; steals tried %d'%(n,f('ask',b),1e3*f('go',b)/f('ask',b),f('fast',b)/f('ask',b),100*f('two',b)/f('ask',b),f('tries',b)) for b,n in ((1,'first'),(2,'second'))),'| odds read with the new lead on and off %d, different %d'%(sum(j['read']//20 for j in J),sum(j['differ'] for j in J)))
