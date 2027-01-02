# my own classification of an error that lost an out, from Retrosheet alone; compare with the session's plays (counts only)
import sys,os,re,pickle,collections
W=sys.argv[1]; rows=pickle.load(open(W+'/mine.pkl','rb'))
def errors(basic,mods,av):
    E=[]   # (type, charged, on whom, first fielder)
    m=re.fullmatch(r'E(\d)',basic)
    if m: E.append(('T' if any(x.startswith('TH') for x in mods) else 'F',int(m[1]),'B',int(m[1])))
    m=re.fullmatch(r'(\d+)E(\d)',basic)
    if m: E.append(('C',int(m[2]),'B',int(m[1][0])))
    for a in filter(None,av.split(';')):
        who=a[0]
        for g in re.findall(r'\(([^()]*)\)',a):
            if 'INT' in g or 'OBS' in g: continue
            q=re.match(r'(\d*)E(\d)(/TH)?',g)
            if q: E.append(('T' if q[3] else 'C' if q[1] else 'F',int(q[2]),who,int(q[1][0]) if q[1] else int(q[2])))
    return E
def traj(mods):
    for x in mods:
        if x in('FO','FINT','FL','PASS') or x.startswith('FL') and not x[2:3].isdigit() and x!='F': 
            if x.startswith('FL'): continue
            continue
        if x[:1] in 'GLFP' and x[:2] not in('FO',): return x[0]
    return ''
def bunt(mods): return any(re.match(r'(B[GPLF]?\d*[A-Z+-]*$|BG|BP|BL|BF|SH)',x) for x in mods)
P=[]; tot=collections.Counter()
for (y,gid,gt,inn,half,occ,outs,end,bat,made,basic,mods,av,pit) in rows:
    if gt!='regular' or bat is None: continue
    if not re.match(r'(\d|FC|E\d|S\d*$|D\d*$|DGR|T\d*$|H\d*$|HR)',basic): continue
    hit=bool(re.fullmatch(r'(S|D|DGR|T|H|HR)\d*',basic)); E=errors(basic,mods,av)
    if not E or hit or made>0: continue
    tot['lost an out']+=1
    if bunt(mods): tot['bunt']+=1; continue
    t,by,who,first=E[0]
    m=re.match(r'(?:FC)?(\d)',basic); 
    if m: first=int(m[1])
    tj=traj(mods); air=tj in('L','F','P'); o1=1 in occ
    if t=='F' and air: k='dropOut' if by>=7 else 'dropIn'
    else:
        k={'F':'fumble','T':'wild','C':'catch'}[t]
        if who=='1' and outs<2 and first in(1,3,4,5,6) and tj=='G' and o1: k='feed'
    o=sum(1<<(b-1) for b in occ); e=(bat,)+tuple(end.get(b,0) for b in (1,2,3)); P.append((k,y,o,int(outs==2),e,gid,inn,half,outs))
    tot[k]+=1; tot['traj unknown']+= tj==''
pickle.dump(P,open(W+'/myplays.pkl','wb')); print(dict(tot))
