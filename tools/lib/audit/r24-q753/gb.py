# own check of gate (b) and (a) of 751a ruling 3, from the recorder's count files only
import json, math, sys
R='/root/w/r753/'; SEEDS=[699,700,701,702]; ARMS=['joined3','joined3n','y8','y8n']
KINDS=[('fumble','fumble'),('wild','wild throw'),('feedUp','feed'),('catch','missed catch'),('dropOut','outfield drop'),('dropIn','infield drop')]
G={(a,s):json.load(open(R+'%s-%d.g3'%(a,s))) for a in ARMS for s in SEEDS}
D={(a,s):json.load(open(R+'%s-%d.gd'%(a,s))) for a in ARMS for s in SEEDS}
print('== (a) ==')
tot=0
for a in ARMS:
    ng=0; pr=0; bad=0; types={}; kinds=0; mis=0
    for s in SEEDS:
        g=G[(a,s)]; n=sum(g['games'].values()); ng+=n; pr+=g['problems']; bad+=g['badGames']; kinds+=len(g['kinds']); mis+=sum(g['mis'].values())
        for t,v in g['games'].items(): types[t]=types.get(t,0)+v
        lg=open(R+'%s-%d.log'%(a,s)).read(); import re
        m=re.search(r'seed (\d+)\): (\d+) games',lg); assert m and int(m.group(1))==s, (a,s)
        if int(m.group(2))!=n: print('  MISMATCH log games',a,s,m.group(2),n)
        import os
        if not os.path.exists(R+'%s-%d/ok'%(a,s)): print('  NO OK',a,s)
    tot+=ng
    print(a,'games',ng,types,'problems',pr,'badGames',bad,'problem kinds',kinds,'draws not in log as drawn',mis)
print('all games',tot)
print('== (b) ==')
def stat(a,k,seeds=SEEDS):
    n=sum(D[(a,s)][k][0] for s in seeds); S=sum(D[(a,s)][k][1] for s in seeds); Q=sum(G[(a,s)]['sq'].get(k,0) for s in seeds); dr=sum(D[(a,s)][k][2] for s in seeds)
    m=S/n; var=(Q/n-m*m)*n/(n-1); return n,m,math.sqrt(var/n),dr,var
def sd(x):
    m=sum(x)/len(x); return math.sqrt(sum((v-m)**2 for v in x)/(len(x)-1))
for pair in [('y8','joined3'),('y8n','joined3n'),('joined3','joined3n'),('y8','y8n')]:
    print('--',pair[0],'less',pair[1])
    for k,name in KINDS:
        n1,m1,e1,d1,v1=stat(pair[0],k); n2,m2,e2,d2,v2=stat(pair[1],k)
        gap=(m1-m2)/math.hypot(e1,e2)
        # binomial-form error on the chance: as if each draw were a coin of the mean chance
        b1=math.sqrt(m1*(1-m1)/n1); b2=math.sqrt(m2*(1-m2)/n2); gbin=(m1-m2)/math.hypot(b1,b2)
        # season spread of the chance a draw: sd of the four season means / 2, each arm
        s1=[stat(pair[0],k,[s])[1] for s in SEEDS]; s2=[stat(pair[1],k,[s])[1] for s in SEEDS]
        gss=(m1-m2)/math.hypot(sd(s1)/2,sd(s2)/2)
        dd=[x-y for x,y in zip(s1,s2)]; gpair=(sum(dd)/4)/(sd(dd)/2)
        # what was drawn: errors of draws, binomial
        if k=='feedUp':
            # drawn feed errors: 'feed' drawn over feedUp chances
            d1=sum(D[(pair[0],s)]['feed'][2] for s in SEEDS); d2=sum(D[(pair[1],s)]['feed'][2] for s in SEEDS)
        p1=d1/n1; p2=d2/n2; gdr=(p1-p2)/math.hypot(math.sqrt(p1*(1-p1)/n1),math.sqrt(p2*(1-p2)/n2))
        print('%-14s n %6d %6d | x1000 %8.3f (%.3f)  %8.3f (%.3f) gap %+5.2f | binomial-form (%.3f,%.3f) gap %+5.2f | season-spread (%.3f,%.3f) gap %+5.2f paired-t(3df) %+5.2f | drawn %d %d x1000 %.3f %.3f gap %+5.2f'%(name,n1,n2,1000*m1,1000*e1,1000*m2,1000*e2,gap,1000*b1,1000*b2,gbin,1000*sd(s1)/2,1000*sd(s2)/2,gss,gpair,d1,d2,1000*p1,1000*p2,gdr))
print('-- chances summed a season (all 7 marks but feedUp+feed counted how? shown: six gate kinds with feedUp; and five kinds + feed)')
for a in ARMS:
    print(a,[round(sum(D[(a,s)][k][1] for k,_ in KINDS),1) for s in SEEDS],[round(sum(D[(a,s)][k][1] for k in ['fumble','wild','catch','dropOut','dropIn','feed']),1) for s in SEEDS], 'sq keys',sorted(G[(a,699)]['sq']))
