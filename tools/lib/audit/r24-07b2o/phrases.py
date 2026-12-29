# 7b2o part 1: the phrases of every play's text, names and numbers out, counted by year. python3 -I -W ignore phrases.py [min] > out/phrases.txt     (after words.py)
import pandas as pd,re,collections,sys,unicodedata
bare=lambda t:''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c))
a=pd.read_pickle('/root/w/pa.pkl'); mn=int(sys.argv[1]) if len(sys.argv)>1 else 1
CAP=r"(?:[A-Z][A-Za-z'’\-]*)"
NAME=re.compile(r"\b"+CAP+r"(?:\s+(?:de los|de la|de|del|la|van|von|da|dos|al|"+CAP+r"))*(?:\s+(?:Jr\.|Sr\.|II|III|IV))?")
POS=r'(?:first baseman|second baseman|third baseman|shortstop|pitcher|catcher|left fielder|center fielder|right fielder|designated hitter)'
EV=re.compile(r'(?:(?<=^)|(?<=[.:] ))(Throwing|Fielding|Missed|Dropped|Wild|Passed|Interference|Foul|Fan|Runner|Batter|Catcher|Balk|Error|Out|On|Obstruction|Pickoff|Defensive|Official|Umpire|Play|Ball|Automatic|Hit|Ruled|After|With)(?= [a-z])')   # event words a sentence starts with
def templ(t):
    t=EV.sub(lambda m:m.group(1).lower(),t); t=re.sub(r"\bd'(?=[A-Z])",'D',t)
    t=re.sub(r"\b(Jr|Sr|St)\.",r"\1",t); t=re.sub(r'\b([A-Z])\.\s?(?=[A-Z])',r'\1',t)   # dots inside names are not ends of sentences
    t=re.sub(r'\(\d+\)','(#)',t); t=NAME.sub('N',t); t=re.sub(r'\d+(st|nd|rd|th)',lambda m:{'1':'b1','2':'b2','3':'b3'}.get(m.group(0)[0],'#'),t); t=re.sub(r'\bN(\s+N)+','N',t)
    t=re.sub(POS+r'( N)?','F',t); t=re.sub(r'(?:F to )+F','FF',t); t=re.sub(r'\b\d+\b','#',t); return t
if __name__=='__main__':
    S=collections.defaultdict(collections.Counter); ex={}
    for y,t in zip(a.y,a.des):
        for s in re.split(r'(?<=[.:])\s+',templ(t)):
            s=s.strip(); S[s][y]+=1; ex.setdefault(s,t)
    ys=sorted(a.y.unique()); print('phrase | '+' '.join(map(str,ys))+' | one play')
    for s,c in sorted(S.items(),key=lambda x:-sum(x[1].values())):
        if sum(c.values())>=mn: print(s,'|',' '.join(str(c[y]) for y in ys),'|',ex[s][:170] if sum(c.values())<400 else '')
