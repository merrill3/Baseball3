# The architect, ruling 678: does a left-hander's pitch take longer to arrive with a man on first and second open? MLB 2024 to 2026 pitch rows. Counts only.
# Time in the air read as (60.5 - extension) / (release speed less 4.5%, a pitch's mean loss by half way), in seconds: a plain reading, the same for both hands.
import gzip,glob,collections,math
S=collections.defaultdict(lambda:[0,0.0,0.0,0.0,0.0]); T=collections.defaultdict(lambda:collections.Counter())
for f in sorted(glob.glob('/root/b3-audit/ruled/pitches-*.tsv.gz')):
    with gzip.open(f,'rt') as g:
        h=g.readline().rstrip('\n').split('\t'); ix={c:i for i,c in enumerate(h)}
        for line in g:
            r=line.rstrip('\n').split('\t')
            if not r[ix['on_1b']] or r[ix['on_2b']]: continue
            try: v=float(r[ix['release_speed']]); e=float(r[ix['release_extension']])
            except ValueError: continue
            t=(60.5-e)/(v*1.4667*.955); k=r[ix['p_throws']]; s=S[k]; s[0]+=1; s[1]+=v; s[2]+=t; s[3]+=t*t; s[4]+=v*v
            pt=r[ix['pitch_type']]; T[k]['fast' if pt in ('FF','SI','FC') else 'other']+=1
o={}
for k in 'RL':
    n,v,t,tt,vv=S[k]; o[k]=(t/n,math.sqrt((tt/n-(t/n)**2)/n))
    print('pitcher %s: pitches %d, mean speed %.2f mph (sd %.1f), seconds in the air %.4f (error %.4f), fastballs, sinkers and cutters %.1f of 100'%(k,n,v/n,math.sqrt(vv/n-(v/n)**2),t/n,o[k][1],100*T[k]['fast']/n))
d=o['L'][0]-o['R'][0]; print('left less right: %+.4f s (error %.4f); at 23 ft/s that is %.2f ft'%(d,math.hypot(o['L'][1],o['R'][1]),23*d))
