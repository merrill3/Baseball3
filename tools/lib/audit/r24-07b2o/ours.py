# 7b2o part 3: our seasons (play637.sh's .ev files) as rows like MLB's, and the same kinds. Writes /root/w/o.pkl (a row an event) and prints the counts.   python3 -I -W ignore ours.py /root/w/r637/hbf-
import json,sys,numpy as np,pandas as pd,collections
from concurrent.futures import ProcessPoolExecutor as Pool
INF={'P','C','1B','2B','3B','SS'}; OF={'LF','CF','RF'}
occ=lambda b:sum(1<<i for i in range(3) if b[i])
def season(a):
    f,s=a; rows=[]; bad=collections.Counter(); g=None; X=[]; ng=0
    def game(g,X):
        log=g['log']; b=[None]*3; o=0; j=0; hf=None; X=[x for x in X if not x['foul']]; 
        for e in log:
            if (e['i'],e['h'])!=hf: hf=(e['i'],e['h']); b=[None]*3; o=0
            k=e['e']; pre=(occ(b),o); r={'s':s,'i':e['i'],'h':e['h'],'park':g['h'],'e':k,'occ':pre[0],'outs':o,'runs':0,'x':None}
            if k in('sub','half'): continue
            if k=='placed': b[e['base']-1]=e['r']; continue
            if k=='pitch': rows.append(dict(r,e='fe',pos=e['fe'],occ2=pre[0],outs2=o,moved=0)); continue
            was=list(b)
            if k=='sb' or k=='adv': 
                t=e['from'] if k=='sb' else e['to']-1
                b[e['from']-1]=None
                if t<3: b[t]=e['r']
            elif k=='cs': b[e['from']-1]=None; o=e['o']
            elif k in('wp','pb','bk','poe','sbe'):
                if e['bs']!=b: bad['bases']+=1
                b=list(e['to']); r['runs']=len(e['sc'])
            elif k=='pa':
                r.update(res=e['res'],runs=len(e['sc']),k3=e.get('k3',0),tag=e.get('tag')); b=list(e['bs']); o=e['o']
                if 'bb' in e:
                    x=X[j]; j+=1; r['x']=x
                    if x['bat']!=e['b'] or [q for q in x['on']]!=was or x['o']!=pre[1]: bad['tie']+=1
            r['from']=e.get('from'); r['occ2']=occ(b) if o<3 else 0; r['outs2']=o
            r['moved']=sum((b.index(i)-was.index(i) if i in b else 0) for i in was if i)+(sum(3-was.index(q['r']) for q in e.get('sc',[]) if q['r'] in was)); rows.append(r)
        if j!=len(X): bad['left']+=1
    for l in open(f):
        d=json.loads(l)
        if d['k']=='g':
            if g: game(g,X)
            g,X=d,[]; ng+=1
        else: X.append(d)
    game(g,X); return rows,ng,bad
def load(pre):
    S=(623,624,625,626)
    with Pool(4) as p: q=list(p.map(season,[(pre+'%d.ev'%s,s) for s in S]))
    print('games',{s:r[1] for s,r in zip(S,q)},'faults',[dict(r[2]) for r in q]); R=pd.DataFrame([i for r in q for i in r[0]]); return R
if __name__=='__main__':
    R=load(sys.argv[1]); RE=pd.read_pickle('/root/w/re.pkl'); RE=np.c_[RE[:,:3],np.zeros(8)]; R['w']=R.runs+RE[R.occ2.values,R.outs2.values]-RE[R.occ.values,R.outs.values]; R.loc[R.i>8,'w']=np.nan
    g=lambda k,d=None:pd.Series([(x.get(k,d) if x else d) for x in R.x],index=R.index)
    R['code']=g('code'); R['bb']=g('bb'); R['fd']=g('fd'); R['bt']=g('bt'); R['kn']=g('kn',0); 
    R['rn']=g('rn'); R['err']=g('err'); R['ex']=g('ex'); R['c']=g('c',0); R['on']=g('on'); R.to_pickle('/root/w/o.pkl')
    x=R[R.x.notna()]; print(len(R),'events; plate appearances',(R.e=='pa').sum(),'balls in play',len(x)); print(R.e.value_counts().to_dict()); print(x.code.value_counts().to_dict())
