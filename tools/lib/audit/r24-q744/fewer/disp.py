# is the luck (got less expected) of an arm-season as wide as draws of those chances make it? by season, with the error from its own games
import json,glob,os,math
H=os.path.dirname(os.path.abspath(__file__)); Z=[]; K=['fumble','wild','catch','feed','dropOut','dropIn']
for O in ('out','out2'):
    for f in sorted(glob.glob(H+'/'+O+'/*-*.json')):
        d=json.load(open(f)); n=os.path.basename(f)[:-5]; got=sum(d['kind'].get(k,0) for k in K); ex=sum(d['C']['feedChain' if k=='feed' else k][1] for k in K)
        fp=d['C']['fumble'][1]/d['C']['fumble'][0]; sd=math.sqrt(ex-d['C']['fumble'][1]*fp); pg=d.get('pg'); sg=math.sqrt(sum((p[0]-p[1]/1e4)**2 for p in pg)) if pg else float('nan')
        Z.append((n,got,ex,got-ex,sd,sg,(got-ex)/sd)); print('%-16s got %4d expected %7.1f luck %+6.1f ; error by the chances %.1f, by its own games %.1f ; %+.2f'%Z[-1])
z=[x[6] for x in Z]; print('arm-seasons %d: mean of luck in errors %+.2f (should be 0, its error %.2f); spread %.2f (should be 1); sum of squares %.1f on %d; past two errors %d'%(len(z),sum(z)/len(z),1/math.sqrt(len(z)),math.sqrt(sum(v*v for v in z)/len(z)),sum(v*v for v in z),len(z),sum(abs(v)>2 for v in z)))
for nm,sel in (('631-634',lambda n:n[-3:].isdigit()),('own seasons',lambda n:'v744' in n),('levers on',lambda n:n.startswith('y6')),('levers off',lambda n:n.startswith('joined3'))):
    q=[x for x in Z if sel(x[0])]; L=sum(x[3] for x in q); V=math.sqrt(sum(x[4]**2 for x in q)); print('  %-12s %2d arm-seasons: luck %+.1f a season (error %.1f), %+.2f errors'%(nm,len(q),L/len(q),V/len(q),L/V))
