# the short table: each arm, errors got, chances, expected, luck; by kind; the pairs. Counts only.   python3 -I table.py out|out2
import json,glob,os,sys,math
H=os.path.dirname(os.path.abspath(__file__)); O=sys.argv[1]; K=['fumble','wild','catch','feed','dropOut','dropIn']; A=['joined3','joined3n','y6','y6n','y6f']
F=sorted(glob.glob(H+'/'+O+'/*-*.json')); D={}
for f in F:
    a,s=os.path.basename(f)[:-5].split('-',1); D[a,s]=json.load(open(f))
R={}
for a in A:
    ss=sorted(s for (x,s) in D if x==a)
    if not ss: continue
    n=len(ss); r=dict(n=n,ss=ss,got={},exp={},ch={},var=0.)
    for k in K:
        r['got'][k]=sum(D[a,s]['kind'].get(k,0) for s in ss)/n; r['exp'][k]=sum(D[a,s]['C'].get('feedChain' if k=='feed' else k,[0,0,0])[1] for s in ss)/n; r['ch'][k]=sum(D[a,s]['C'].get('feedInTime' if k=='feed' else k,[0,0,0])[0] for s in ss)/n
    r['G']=sum(r['got'].values()); r['E']=sum(r['exp'].values()); r['oth']=sum(D[a,s]['kind'].get('otherE',0) for s in ss)/n
    # the luck's own error: sum p(1-p); the fumble's last draw is near .27, the others are small
    fp=sum(D[a,s]['C']['fumble'][1] for s in ss)/max(1,sum(D[a,s]['C']['fumble'][0] for s in ss)); r['sd']=math.sqrt((r['E']-r['exp']['fumble']*fp)/n); R[a]=r
    print('%-8s %d seasons %s: got %.1f a season, expected from its chances %.1f, luck %+.1f (its error %.1f, %+.1f errors); other drops (the old fly chance, no counter) %.1f'%(a,n,ss if O=='out2' else '',r['G'],r['E'],r['G']-r['E'],r['sd'],(r['G']-r['E'])/r['sd'],r['oth']))
print('\nby kind a season: got | chances | expected')
for k in K: print('  %-8s'%k+' || '.join('%s %6.1f | %6.0f | %6.1f'%(a,R[a]['got'][k],R[a]['ch'][k],R[a]['exp'][k]) for a in A if a in R))
on=[a for a in ('y6','y6n','y6f') if a in R]; off=[a for a in ('joined3','joined3n') if a in R]
w=lambda L,f: sum(f(R[a])*R[a]['n'] for a in L)/sum(R[a]['n'] for a in L)
if on and off:
    se=math.hypot(math.sqrt(sum((R[a]['sd']*R[a]['n'])**2 for a in on))/sum(R[a]['n'] for a in on),math.sqrt(sum((R[a]['sd']*R[a]['n'])**2 for a in off))/sum(R[a]['n'] for a in off))
    print('\nlevers on %s less off %s, by seasons: got %+.1f a season = chances %+.1f + luck %+.1f (error %.1f: %+.1f errors)'%(on,off,w(on,lambda r:r['G'])-w(off,lambda r:r['G']),w(on,lambda r:r['E'])-w(off,lambda r:r['E']),w(on,lambda r:r['G']-r['E'])-w(off,lambda r:r['G']-r['E']),se,(w(on,lambda r:r['G']-r['E'])-w(off,lambda r:r['G']-r['E']))/se))
    for k in K: print('   %-8s got %+6.1f = chances %+5.1f + luck %+6.1f ; chances counted %+.0f of %.0f'%(k,w(on,lambda r:r['got'][k])-w(off,lambda r:r['got'][k]),w(on,lambda r:r['exp'][k])-w(off,lambda r:r['exp'][k]),w(on,lambda r:r['got'][k]-r['exp'][k])-w(off,lambda r:r['got'][k]-r['exp'][k]),w(on,lambda r:r['ch'][k])-w(off,lambda r:r['ch'][k]),w(off,lambda r:r['ch'][k])))
for x,y in (('y6','joined3'),('y6n','joined3n'),('joined3','joined3n'),('y6','y6n'),('y6f','joined3'),('y6','joined3n'),('y6n','joined3')):
    if x in R and y in R: print('  %s less %s: got %+.1f = chances %+.1f + luck %+.1f (%.1f)'%(x,y,R[x]['G']-R[y]['G'],R[x]['E']-R[y]['E'],(R[x]['G']-R[x]['E'])-(R[y]['G']-R[y]['E']),math.hypot(R[x]['sd'],R[y]['sd'])))
