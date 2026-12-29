# 7b2q6 part 2: Retrosheet's code for each of MLB's plays (bunts.py's join, the code kept). Writes /root/w/code641.pkl (game_pk, at_bat_number, ev). Counts only are printed.   python3 -I -W ignore codes641.py      Then who641() below says how a man was put out at third.
import re,os,runpy
def how(ev,b='2'):
    """how the man from base b was put out at the next, from the code: 'fielder' (the infielder's own first play: thrown, carried or tagged), 'relay' (after the out at first), 'rundown' (more than two hands), None (not told); and the hands"""
    ev=re.sub(r'[!?#]','',ev); head,_,av=ev.partition('.'); n={'1':'2','2':'3','3':'H'}[b]; m=re.search(b+'X'+n+r'\(([0-9]+)',av); h=re.match(r'(\d+)\((\w)\)(\d*)',head)
    if h and h.group(2)==b: return 'fielder',h.group(1)
    if not m: return None,''
    c=m.group(1); first=bool(re.match(r'\d+(?:/|\.|$|\+|\()',head)) and not h
    if first and not head.startswith('FC'): return 'relay',c
    return ('rundown' if len(c)>2 else 'fielder'),c
if __name__=='__main__':
    p=os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2q4/bunts.py'; s=open(p).read(); s=s[:s.index("o=pd.concat(out)")]; g={'__file__':p}; exec(compile(s,p,'exec'),g); pd=g['pd']; o=pd.concat(g['out']); z=g['b'].merge(o,on=['game_pk','inning','h','k']); z[['game_pk','at_bat_number','ev','bu']].to_pickle('/root/w/code641.pkl'); print('balls with a code',len(z))
