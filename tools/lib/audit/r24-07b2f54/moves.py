# 7b2f54: off read50's own row files (t16f in "today's" place): what each setting moves, toward MLB or away, and the pin rows.   python3 moves.py
import re,sys
H=sys.argv[0].rsplit('/',1)[0] if '/' in sys.argv[0] else '.'
PIN={'pitcher gone':'t10 pick, barC','pitcher, out at second of gone':'t10/t13 failP','pitcher, turned of outs at second':'t10 lateP','gone, short':'t11 near.flip','gone, second':'t11 near.flip','double plays, second':'t12b own','double plays, short':'t12b own','failed of gone, the four':'t13 fail','runner past second of failed':'t13 err','first: himself, one out':'t14 own1','first: second first, one':'t14 own1','first: second first, two':'t14 own1','first: himself then second':'t14 own1','own glove, first':'t15','own glove, second':'t15','own glove, third':'t15','own glove, short':'t15','own glove, pitcher':'t15','throw, first':'t16f far','throw, second':'t16f throwBy','throw, third':'t16f throwBy','throw, short':'t16f far','throw, pitcher':'t16f throwIn'}
F=open(H+'/out/moves.txt','w')
for a in ('k50','k75','k150'):
    R=[]
    for l in open(H+'/out/rows54_%s.txt'%a).read().split('\n')[1:]:
        if not l: continue
        p=l.split(' | '); g=p[0][:2]; n=p[0][2:].strip(); q=[re.match(r'(\S+) \((.*)\) (\S+) (.*)',x).groups() for x in p[1:4]]; M,T,K=q
        z=lambda x:float(x[3].rstrip('*')); R.append((g,n,float(M[0]),float(T[0]),z(T),float(K[0]),z(K),(float(K[0])-float(T[0]))/max((float(K[2])**2+float(T[2])**2)**.5,1e-9)))
    mv=[r for r in R if abs(r[7])>2]; to=[r for r in mv if abs(r[6])<abs(r[4])]; aw=[r for r in mv if abs(r[6])>=abs(r[4])]; f=lambda r:'%s%s MLB %.4g, %.4g (%+.1f) to %.4g (%+.1f)'%(r[0].strip()+': ',r[1],r[2],r[3],r[4],r[5],r[6])
    for s in ('== %s: of %d rows, %d move past two errors: %d toward MLB, %d away | past two of MLB: t16f %d, %s %d'%(a,len(R),len(mv),len(to),len(aw),sum(abs(r[4])>2 for r in R),a,sum(abs(r[6])>2 for r in R)),):
        print(s); print(s,file=F)
    for nm,L in (('toward',to),('away',aw)):
        for r in sorted(L,key=lambda r:abs(r[6])-abs(r[4]),reverse=nm=='away'): print('  ',nm,f(r),file=F)
    s='  pins moved past two errors: '+'; '.join('%s [%s] %.4g to %.4g (MLB %.4g, now %+.1f; moved %+.1f)'%(r[1],PIN[r[1]],r[3],r[5],r[2],r[6],r[7]) for r in mv if r[1] in PIN); print(s); print(s,file=F)
    print('  still: '+'; '.join(r[1] for r in R if r[1] in PIN and r not in mv))
