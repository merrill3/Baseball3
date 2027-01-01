# 7b2y3a (729): shared. MLB's plays (645's codes, bunts kept) and ours (rec729.js) as rows alike. Counts only.
import sys,os,json,re; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2y')
import pandas as pd,numpy as np
from lib645 import parse,PN,NP
S=(631,632,633,634); POS=list(PN.values()); BALL=['ground','line','fly','pop']
def ball(la): return np.select([la<10,la<25,la<=50,la>50],BALL,'?')
def mlb():
    f='/root/w/m729.pkl'
    if os.path.exists(f): return pd.read_pickle(f)
    b=pd.read_pickle('/root/w/m645.pkl'); b=b[b.ev.notna()].reset_index(drop=True); R=[]
    for ev,loc,ends,bend in zip(b.ev,b.hit_location,b.ends,b.bend):
        bs,first,er,mods=parse(ev,loc); out=sum(v==0 for v in ends.values())+(bend==0); hit=bool(re.match(r'(S|D|DGR|T|H|HR)\d*$',bs)); e=er[0] if er else None
        k=None if not e else 'hit' if hit else 'first' if out==0 else 'out'; b1=np.nan
        if k=='first': b1=1 if e[3]=='B' else int(e[3])+1
        tj=next((m[0] for m in mods if re.match(r'[FLPG](?!O$|DP|TP)',m)),''); R.append((bs,first,hit,out,k,e and e[0],e and e[1],e and e[3],b1,len(er),tj,bool(re.match(r'E\d$|\d*E\d$',bs)),ends.get(1),ends.get(2),ends.get(3)))
    R=pd.DataFrame(R,columns='bs pos hit made k E by who b1 ne tj roe r1 r2 r3'.split()); b=pd.concat([b.drop(columns=['k']),R],axis=1)
    b['ball']=np.where(b.launch_angle.notna(),ball(b.launch_angle),b.tj.map({'G':'ground','L':'line','F':'fly','P':'pop'}).fillna('?')); b['o']=b.outs_when_up; b['bt']=b.bend; b['what']=what(b); b.to_pickle(f); return b
def what(b):
    air=b.ball.isin(['line','fly','pop']); w=pd.Series(None,index=b.index,dtype=object); F=b.k.eq('first')
    w[F&b.E.eq('F')&~air]='fumble'; w[F&b.E.eq('F')&air]='drop'; w[F&b.E.eq('T')]='wild'; w[F&b.E.eq('C')]='catch'; w[b.k.eq('hit')]='hit'; w[b.k.eq('out')]='onout'; return w
def ours(a):
    f='/root/w/o729-%s.pkl'%a
    if os.path.exists(f): return pd.read_pickle(f)
    R=[]; g=0; RT={}; X=dict(games=0,sbe=0,poe=0,fe=0)
    for s in S:
        for l in open('/root/w/r729/%s-%d.ev'%(a,s)):
            x=json.loads(l); k=x.get('k')
            if k=='levers': continue
            if k=='game':
                g+=1; X['games']+=1
                for z in ('sbe','poe','fe'): X[z]+=x[z]
                continue
            if k=='re':
                for c,(r,n) in x['RT'].items(): q=RT.setdefault(int(c),[0,0]); q[0]+=r; q[1]+=n
                continue
            rn=x.get('rn') or [None]*3; er=x.get('err'); R.append(dict(y=s,game_pk=g,k0=k,P=x.get('pos'),t=x.get('t'),p=x.get('p'),st=x.get('st'),m=x.get('m') if k=='a' else None,hard=x.get('hard'),d=x.get('d'),b=x.get('b'),rl=x.get('rl'),car=x.get('car'),o=x['o'],occ=sum(1<<i for i in range(3) if x['on'][i]),foul=x['foul'],code=x.get('code'),la=x['la'],ev0=x['ev'],bt=x.get('bt'),r1=rn[0],r2=rn[1],r3=rn[2],err=er if isinstance(er,str) else None,et=x['et'],x=x['x'],no=x['no'],far=x['far'],rest=x.get('rest'),i=x['i']))
    o=pd.DataFrame(R); o['ball']=ball(o.la); o['hit']=o.code.isin(['1B','2B','3B','HR']); E=o.code.eq('E')&(o.foul==0); o['what']=None; gg=o.k0.eq('g'); fu=E&gg&(o.b.isna()|(o.et-o.t).abs().lt(.002))
    o.loc[E&o.k0.eq('a'),'what']='drop'; o.loc[E&gg&~fu,'what']='wild'; o.loc[fu,'what']='fumble'; o.loc[(o.x==1)&o.hit,'what']='hit'; o.loc[(o.x==1)&~o.hit&(o.no==1),'what']='feed'; o.loc[(o.x==1)&~o.hit&(o.no==0),'what']='onout'; o.loc[(o.foul==1)&o.err.notna(),'what']='foul'
    o['roe']=E; o['by']=o.err.map(NP); o['pos']=o.P.map(NP); z=[(r1,r2,r3,b) for r1,r2,r3,b in zip(o.r1,o.r2,o.r3,o.bt)]; o['made']=[sum(v==0 for v in q if v is not None and v==v) for q in z]
    r=o[['r1','r2','r3']].astype(float).values; bt=o.bt.astype(float).values; o['runs']=(r==4).sum(1)+(bt==4); o['outs2']=o.o+o.made; o['occ2']=sum(((r==i).any(1)|(bt==i))*(1<<(i-1)) for i in (1,2,3)); ov=o.outs2>=3; RE=pd.read_pickle('/root/w/re645.pkl')
    o['w']=np.where(ov,0,o.runs)+RE[np.where(ov,0,o.occ2).astype(int),o.outs2.clip(0,3).astype(int)]-RE[o.occ.values,o.o.values]
    o.attrs.update(X=X,RT={k:v[0]/v[1] for k,v in RT.items()}); o.to_pickle(f); return o
def season(b): return 2430/b.groupby('y').game_pk.nunique()
def cnt(b,m,O=None):   # a league-season's count and by year
    f=season(b); n=b[m].groupby('y').size().reindex(f.index).fillna(0); return n.sum()*2430/(2430/f).sum(),list((n*f).round(0).astype(int))
def proof(M,A):
    print('proof, balls in play a game: MLB %.2f'%(len(M)/M.game_pk.nunique())+''.join('; %s %.2f'%(a,(o.foul==0).sum()/o.game_pk.nunique()) for a,o in A.items()))
def load(A=('joined','off')): M=mlb(); O={a:ours(a) for a in A}; proof(M,O); return M,O
def err1(p,n,v): return max(np.sqrt(max(p*(1-p),1e-9)/max(n,1)),np.std(v,ddof=1)/np.sqrt(len(v)) if len(v)>1 else 0)
def rate(d,m,per=1000):
    n=len(d); p=m.mean() if n else np.nan; v=[x.mean() for _,x in m.groupby(d.y)]; return '%.1f (%.1f) [%s] of %d'%(per*p,per*err1(p,n,v),' '.join('%.1f'%(per*q) for q in v),n)
