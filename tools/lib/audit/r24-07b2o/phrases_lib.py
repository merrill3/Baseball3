# 7b2o: a play's words coded: positions to P C 1B .. RF in <>, the batter and the runners to {B} {1} {2} {3}, other names to N, numbers to #.
import re,unicodedata
bare=lambda t:''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c))
PO={'pitcher':'P','catcher':'C','first baseman':'1B','second baseman':'2B','third baseman':'3B','shortstop':'SS','left fielder':'LF','center fielder':'CF','right fielder':'RF','designated hitter':'DH'}
EV=re.compile(r'(?:(?<=^)|(?<=[.:] ))(Throwing|Fielding|Missed|Dropped|Wild|Passed|Interference|Foul|Fan|Runner|Batter|Catcher|Balk|Error|Out|On|Obstruction|Pickoff|Defensive|Official|Umpire|Play|Ball|Automatic|Hit|Ruled|After|With)(?= [a-z])')
W=r"[A-Z][A-Za-z'\-]*"
NAME=re.compile(r"(?<![<{])\b"+W+r"(?:\s+(?:de los|de la|de|del|la|van|von|da|dos|al|"+W+r"))*")
def flat(t):
    t=re.sub(r"\bSt\.","St",t); t=re.sub(r"\b(Jr|Sr)\.(?!\s+[A-Z]|$)",r"\1",t); return re.sub(r'\b([A-Z])\.\s?(?=[A-Z])',r'\1',t)
def code(t,who):
    t=flat(t); has={}
    for k,n in who.items():
        if not n: continue
        n=re.sub(r'\.$','',flat(n)); 
        if n in t: t=re.sub(re.escape(n)+r'(?![A-Za-z])(?: (?:Jr|Sr|II|III|IV)\b)?','{'+{'B':'B','1':'1','2':'2','3':'3'}[k]+'}',t); has[k]=1
    t=EV.sub(lambda m:m.group(1).lower(),t); t=re.sub(r"\bd'(?=[A-Z])",'D',t)
    t=re.sub(r'\b('+'|'.join(PO)+r') (?=[A-Z{])',lambda m:'<'+PO[m.group(1)]+'> ',t)
    t=re.sub(r'(<\w+>) (?:\{[B123]\}|'+W+r"(?:\s+(?:de los|de la|de|del|la|van|von|da|dos|al|"+W+r'))*)',r'\1',t)
    t=re.sub(r'\(\d+\)','(#)',t); t=NAME.sub('N',t); t=re.sub(r'\bN(\s+N)+','N',t)
    t=re.sub(r'\b1st\b','b1',re.sub(r'\b2nd\b','b2',re.sub(r'\b3rd\b','b3',t))); t=re.sub(r'^((?:[^:]*: )?)N (?=(?:strikes|called|walks|hit by|grounds|flies|lines|pops|singles|doubles|triples|homers|hits|out on|reaches|bunt|ground bunts))',r'\1{B} ',t)
    return t.strip(),has
def ends(t,has):
    e=[];at=[]
    for k in 'B123':
        x=y=None
        if k in has:
            q=r'\{'+k+r'\} '
            for m in re.finditer(q+r'(scores|steals \(#\) (?:b[23]|home)|to b([123])|(?:is )?out at (b1|b2|b3|home)|caught stealing (b2|b3|home)|doubled off(?: (b[123]))?|advances to b([123]))',t):
                w=m.group(1)
                if w=='scores' or w.endswith('home') and w.startswith('steals'): x,y=4,None
                elif w.startswith('steals'): x,y=int(w[-1]),None
                elif m.group(2): x,y=int(m.group(2)),None
                elif m.group(6): x,y=int(m.group(6)),None
                else:
                    b=m.group(3) or m.group(4) or m.group(5) or 'b0'; x,y=0,4 if b=='home' else int(b[1])
        e.append(x); at.append(y)
    return tuple(e+at)
