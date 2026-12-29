# my own count: tries of second by outs and by score, Retrosheet 2024 and 2025. Prints counts only.
import glob,re,collections,sys
ERR=re.compile(r'\(\d*E\d')
def outs_runs(ev):
    basic,_,adv=ev.partition('.')
    advs=[a for a in adv.split(';') if a]
    o=0; r=0
    bx=any(a.startswith('BX') for a in advs); bsafe=any(a.startswith('B-') for a in advs)
    for a in advs:
        if 'X' in a[:3]:
            if not ERR.search(a): o+=1
            elif a[2]=='H': r+=1
        elif a[1:3]=='-H': r+=1
    for part in basic.split(';'):
        for sub in part.split('+'):
            m=sub.split('/')[0]
            if not m: continue
            if m[0]=='K':
                if not bsafe and not bx: o+=1
            elif m.startswith(('CS','POCS','PO')):
                if not ERR.search(sub) and not re.search(r'\([^)]*E',sub): o+=1
            elif m.startswith('HR') or (m[0]=='H' and not m.startswith('HP')):
                if not any(a.startswith('B') for a in advs): r+=1
            elif m[0].isdigit():
                g=re.findall(r'\((B|1|2|3)\)',m); o+=len(g)
                tail=re.sub(r'.*\)','',m) if g else m
                if 'B' not in g and tail and 'E' not in tail and not bsafe and not bx: o+=1
    return o,r
T=collections.Counter(); bad=0; half=0; runs=collections.Counter()
for f in sorted(glob.glob('retro/*.EV*')):
    y=f.split('/')[-1][:4]
    key=None; outs=0; sc=[0,0]
    for l in open(f,encoding='latin-1'):
        if l.startswith('id,'): key=None; outs=0; sc=[0,0]; continue
        if not l.startswith('play,'): continue
        p=l.rstrip('\n').split(',')
        k=(p[1],p[2]); ev=p[6]
        if k!=key:
            if key is not None:
                half+=1
                if outs!=3: bad+=1
            key=k; outs=0
        if ev=='NP': continue
        side=int(p[2]); d=sc[side]-sc[1-side]
        try2=('SB2' in ev) or ('CS2' in ev)
        if try2:
            b='b4' if d<=-4 else 'b23' if d<=-2 else 'b1' if d==-1 else 'lvl' if d==0 else 'a1' if d==1 else 'a23' if d<=3 else 'a4'
            T[(y,'o',min(outs,2))]+=1; T[(y,'s',b)]+=1; T[(y,'n',0)]+=1
        o,r=outs_runs(ev); outs+=o; sc[side]+=r; runs[y]+=r
print('half innings',half,'not ending on 3 outs',bad,'(walk-offs and game ends are in it)'); print('runs',dict(runs))
for y in ('2024','2025'):
    n=T[(y,'n',0)]
    print(y,'tries',n,'by outs',[T[(y,'o',i)] for i in range(3)],[round(100*T[(y,'o',i)]/n,1) for i in range(3)])
    print('   by score b4 b23 b1 lvl a1 a23 a4',[T[(y,'s',b)] for b in ('b4','b23','b1','lvl','a1','a23','a4')])
