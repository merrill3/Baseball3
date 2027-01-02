# 7b2y3d2 (747): the guard with the failed feed's whole chance, from the second play of the same seasons (D=/root/w/r747b sh play747.sh hit ..), and that they are the same games.   python3 -I guardup747.py > out/guardup747.txt
import json,filecmp
K=['fumble','wild','catch','feedUp','dropOut','dropIn']; g=lambda a,s:json.load(open('/root/w/r747b/%s-%d.gd'%(a,s)))
for a in ('y7','joined3','y7n','joined3n','y7f'):
    S=(631,632,633,634); same=all(filecmp.cmp('/root/w/r747/%s-%d.ev'%(a,s),'/root/w/r747b/%s-%d.ev'%(a,s),False) for s in S); G=[g(a,s) for s in S]; w=[sum(x[k][1] for k in K) for x in G]
    print('%-8s same games %s; expected a season %.1f %s: %s'%(a,same,sum(w)/4,[round(x) for x in w],', '.join('%s %.1f'%(k,sum(x[k][1] for x in G)/4) for k in K)),'| feeds in time %.0f'%(sum(x['feedUp'][0] for x in G)/4))
