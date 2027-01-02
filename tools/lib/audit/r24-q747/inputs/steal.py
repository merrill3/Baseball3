# my own count of made steals and the throws that got away, from my own parse (counts only)
import sys,re,pickle,collections
rows=pickle.load(open(sys.argv[1]+'/mine.pkl','rb')); C=collections.Counter(); who=collections.defaultdict(collections.Counter); PN={1:'P',2:'C',3:'1B',4:'2B',5:'3B',6:'SS',7:'LF',8:'CF',9:'RF'}
dbl=collections.Counter(); notfirst=0; games=set(); ext=collections.defaultdict(collections.Counter)
for (y,gid,gt,inn,half,occ,outs,end,bat,made,basic,mods,av,pit) in rows:
    if gt!='regular': continue
    games.add(gid)
    x=basic
    m=re.match(r'^(K\d*|W|IW|I)\+(.*)$',basic)
    if m: x=m[2]
    sb=[{'2':2,'3':3,'H':4}[b] for b in re.findall(r'(?<![A-Z])SB([23H])',x)]
    if not sb: continue
    if not x.startswith('SB'): notfirst+=1
    lead=max(sb); ncs=len(re.findall(r'CS[23H]',x))
    if lead==4: C['home']+=1; C['home err']+=bool(re.search(r'E\d',basic+' '+av)); continue
    p=re.sub(r'[.>*]','',pit)   # '+1' is the catcher's throw; N (no pitch) kept
    po=bool(re.search(r'(?<!\+)[123]$',p)); C['nostring']+= p==''
    errs=re.findall(r'\d*E(\d)',av)+re.findall(r'\d*E(\d)',basic); err=bool(errs)
    extra=end[lead-1]-lead; third=(3 in occ) and lead==2; scored=third and end[3]==4; moved=err and (extra>0 or scored)
    cat=('2e' if not third else '2t') if lead==2 else '3'
    key=('po ' if po else '')+cat; C[key]+=1; C[key+' err']+=moved; C[key+' anyerr']+=err
    if len(sb)>1: dbl[key]+=1; dbl[key+' err']+=moved
    if ncs: C[key+' with CS']+=1
    if extra<0: C[key+' lead out after']+=1
    if moved and not po: who[cat][PN[int(errs[0])]]+=1; ext[cat][(extra,int(bool(scored)))]+=1
    if not po and err and not moved: C['err nobody moved']+=1
    # trailing runners on an error
    if moved and not po:
        for b in occ:
            if b!=lead-1 and (b+1) not in sb and not (b==3): C['trail moved' if end[b]>b else 'trail stayed']+=1
    if not po:
        C[cat+' y%d'%y]+=1; C[cat+' y%d err'%y]+=moved
G=len(games); print('regular games',G)
for k in ('2e','2t','3'):
    n,e=C[k],C[k+' err']; print('%-3s steals %5d errors moved %3d  of 100: %.2f   any error %d   | pickoff breaks: steals %d errors %d | double steals among them %d (errors %d) | with a CS on the play %d | lead out after %d | by year %s'%(k,n,e,100*e/n,C[k+' anyerr'],C['po '+k],C['po '+k+' err'],dbl[k],dbl[k+' err'],C[k+' with CS'],C[k+' lead out after'],[(C[k+' y%d'%y],C[k+' y%d err'%y]) for y in (2024,2025,2026)]))
print('pickoff breaks whole: steals',sum(C['po '+k] for k in ('2e','2t','3')),'errors',sum(C['po '+k+' err'] for k in ('2e','2t','3')))
print('steals of home plays',C['home'],'with error',C['home err'],'| steal plays whose running event does not START with SB',notfirst,'| no pitch string',C['nostring'],'| errors nobody moved',C['err nobody moved'])
print('who',{k:dict(v) for k,v in who.items()}); print('extra bases of lead, third scored',{k:dict(v) for k,v in ext.items()}); print('trailing runners on a throw that got away: moved',C['trail moved'],'stayed',C['trail stayed'])
