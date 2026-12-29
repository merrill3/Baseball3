# 7b2o: Retrosheet's event files (the public mirror, a git clone kept outside this repository), every play with its bases, outs and runs before and after. Writes /root/w/retro.pkl.   python3 -I -W ignore retro.py FOLDER_WITH_SEASONS
#   A code's rules: an advance with X is out unless its first bracket has an error and no later bracket holds a plain putout; K, W and the like may carry a second event after a +.
import re,sys,glob,os,pandas as pd,collections
def adv(s):
    out=[]
    for a in filter(None,s.split(';')):
        m=re.match(r'([B123])([-X])([123H])(.*)$',a)
        if not m: out.append(('?',a)); continue
        b,k,e,p=m.groups(); ps=re.findall(r'\(([^()]*)\)',p); o=k=='X'
        if o and any(re.search(r'E\d',q) for q in ps) and not any(re.fullmatch(r'\d+(/.*)?',q) for q in ps): o=False
        out.append((b,4 if e=='H' else int(e),o,ps))
    return out
def play(t,occ):
    """(ends {runner: 0 out, 1..4}, note) for one event text; occ {1,2,3: runner on}"""
    t=re.sub(r'[!?#]','',t); head,_,av=t.partition('.'); A=adv(av)
    if any(x[0]=='?' for x in A): raise ValueError('advance')
    base=head.split('/')[0]; 
    # brackets may hold a slash: cut only at slashes outside them
    base=re.match(r'(?:[^/(]|\([^)]*\))*',head).group(0); end={r:r for r in occ}; bat=None
    def run(ev):
        nonlocal bat
        for e in ev.split(';'):
            m=re.match(r'(SB|CS|POCS)([23H])(.*)$',e)
            if m:
                k,b,p=m.groups(); to=4 if b=='H' else int(b); ps=re.findall(r'\(([^()]*)\)',p)
                end[to-1]=to if k=='SB' or any('E' in q for q in ps) else 0; continue
            m=re.match(r'PO([123])(.*)$',e)
            if m: 
                if 'E' not in m.group(2): end[int(m.group(1))]=0
                continue
            if re.match(r'(WP|PB|BK|DI|OA|NP|E\d|FLE\d)',e): continue
            raise ValueError('event '+e)
    if re.match(r'(SB|CS|PO|WP|PB|BK|DI|OA|NP|FLE)',base): run(base)
    elif re.match(r'K',base): 
        b,_,x=base.partition('+'); bat=0
        if x: run(x)
        if re.search(r'E\d',b): bat=1
    elif re.match(r'(IW|I|W)(\+|$)',base): 
        bat=1; x=base.partition('+')[2]
        if x: run(x)
    elif re.match(r'(HP|C)$',base): bat=1
    elif re.match(r'(HR|H)\d*$',base): bat=4; end={r:4 for r in occ}
    elif re.match(r'S\d*$',base): bat=1
    elif re.match(r'DGR\d*$',base) or re.match(r'D\d*$',base): bat=2
    elif re.match(r'T\d*$',base): bat=3
    elif re.match(r'E\d$',base) or re.match(r'FC\d?$',base) or re.match(r'\d*E\d$',base): bat=1
    elif re.match(r'[\d()B]+$',base) or re.match(r'\d+',base):
        tk=re.findall(r'(\d+)(?:\(([B123])\))?',base); bat=1; 
        if 'E' in base: pass
        else:
            for f,w in tk:
                if w=='B': bat=0
                elif w: end[int(w)]=0
            if not tk[-1][1]: bat=0
    else: raise ValueError('basic '+base)
    if bat==1 and re.match(r'(IW|I|W|HP|C)',base):   # forced runners move
        k=1
        while k in occ and end.get(k)==k: end[k]=k+1; k+=1
    for b,to,o,ps in A:
        if b=='B': bat=0 if o else to
        else: end[int(b)]=0 if o else to
    if bat and bat<4:   # a runner forced up whose advance isn't written: 5(2)/FO.B-1
        held={bat}
        for r in sorted(end):
            while end[r] in held and 0<end[r]<4: end[r]+=1
            if 0<end[r]<4: held.add(end[r])
    return end,bat
if __name__=='__main__':
    rows=[]; bad=collections.Counter(); ex={}
    for y in (2024,2025,2026):
        for f in sorted(glob.glob(os.path.join(sys.argv[1],str(y),'*.EV?'))):
            gid=None; 
            for L in open(f,encoding='latin-1'):
                c=L.rstrip('\r\n').split(',')
                if c[0]=='id': gid=c[1]; hf=None; info={}; pend=None; n=0
                elif c[0]=='info' and len(c)>2: info[c[1]]=c[2]
                elif c[0]=='radj': pend=int(c[2])
                elif c[0]=='play':
                    inn,h,bt,cnt,pit,ev=int(c[1]),int(c[2]),c[3],c[4],c[5],','.join(c[6:])
                    if (inn,h)!=hf: hf=(inn,h); occ=set(); outs=0
                    if pend: occ.add(pend); pend=None
                    if ev=='NP': continue
                    try: end,bat=play(ev,occ)
                    except ValueError as e: bad[str(e)[:14]]+=1; ex.setdefault(str(e)[:14],ev); end,bat={r:r for r in occ},None
                    o=sum(v==0 for v in end.values())+(bat==0); runs=sum(v==4 for v in end.values())+(bat==4)
                    n+=1; new={v for v in list(end.values())+([bat] if bat else []) if v and v<4}
                    lost=sum(1 for v in list(end.values())+([bat] if bat else []) if v and v<4)-len(new)
                    rows.append((y,gid,info.get('gametype','regular'),info.get('hometeam'),inn,h,bt,cnt,pit,ev,sum(1<<(b-1) for b in occ),outs,sum(1<<(b-1) for b in new),outs+o,runs,-1 if bat is None else bat,{r:end[r] for r in end},lost,n)); occ=new; outs+=o
    R=pd.DataFrame(rows,columns='y gid type home inn half bat cnt pit ev occ outs occ2 outs2 runs bend ends lost n'.split()); R.to_pickle('/root/w/retro.pkl')
    print(len(R),'plays',R.groupby('y').gid.nunique().to_dict(),'types',R.type.value_counts().to_dict()); print('not read',sum(bad.values()),dict(bad.most_common(12)),list(ex.items())[:12])
    print('two runners on one base',(R.lost>0).sum()); e=R.groupby(['gid','inn','half']).outs2.max(); print('outs at the end of a half',e.value_counts().to_dict())
