# 7b2q11: MLB's grounders with a runner on third, none or one out, an infielder's, pitcher's or catcher's: Savant's numbers joined to classes read from Retrosheet's codes. No code, word or name leaves memory; /root/w/r738.pkl holds numbers, ids and class letters. Also /root/w/bunt639.pkl for starts639.py.
#   python3 -I -W ignore mlb738.py ctl    the reader's control: made plays with known answers;   python3 -I -W ignore mlb738.py
import pandas as pd,numpy as np,glob,os,re,sys,importlib.util as iu
from concurrent.futures import ProcessPoolExecutor as Pool
H=os.path.dirname(os.path.abspath(__file__))
def mod(n,p): s=iu.spec_from_file_location(n,H+'/../'+p); m=iu.module_from_spec(s); s.loader.exec_module(m); return m
BASE={'3':4,'2':3,'1':2,'B':1}
def clean(ev): return re.sub(r'[!?#]','',ev)
def read(ev):
    """(first: where the first throw or step went (4 home,3,2,1; 0 nowhere: a hit, a fumble; -1 all safe on a choice, not said), thrown 1 or carried 0, fielder, outs {runner: chain}, hit, err h/f/o: a throw-home error, a fumble, another)"""
    t=clean(ev); head,_,av=t.partition('.'); parts=head.split('/'); b=re.match(r'(?:[^/(]|\([^)]*\))*',head).group(0); mods=head[len(b):]; outs={}; first=None; thrown=1; err=''; hit=0; f=0
    adv=[]
    for a in filter(None,av.split(';')):
        m=re.match(r'([B123])([-X])([123H])(.*)$',a)
        if m: adv.append((m[1],m[2],m[3],re.findall(r'\(([^()]*)\)',m[4])))
    for r,k,e,ps in adv:
        good=[q for q in ps if re.fullmatch(r'\d+(/.*)?',q)]
        if k=='X' and good: outs[r]=(4 if e=='H' else int(e),good[0].split('/')[0])
    bad=' '.join(q for _,_,_,ps in adv for q in ps if 'E' in q)
    def eh(s): return bool(re.search(r'E\d/THH|\dE2\b',s))
    if re.match(r'S\d?$',b) or re.match(r'(D|T)\d?$',b): hit=1; f=int(b[1]) if len(b)>1 else 0; first=0
    elif re.match(r'\d*E\d$',b):
        f=int(b[0]) if b[0]!='E' else int(b[1])
        if re.match(r'\d+E',b): to=int(b[-1]); first={2:4,3:1,4:2,6:2,5:3}.get(to,1); err='h' if first==4 else 'o'
        elif '/TH' in mods: m=re.search(r'/TH([123H])?',mods); first={'H':4,'1':1,'2':2,'3':3,None:1}[m[1]]; err='h' if first==4 else 'o'
        else: first=0; err='f'
    elif re.match(r'FC\d?$',b):
        f=int(b[2]) if len(b)>2 else 0
        if outs:
            r=max(outs,key=lambda r:{'3':3,'2':2,'1':1,'B':0}[r]); first=outs[r][0]; f=f or int(outs[r][1][0]); thrown=len(outs[r][1])>1
        elif eh(bad+' '+mods): first=4; err='h'
        else: first=-1
    elif re.match(r'\d',b):
        tk=re.findall(r'(\d+)(?:\(([B123])\))?',b); ch,w=tk[0]; f=int(ch[0]); first=BASE[w] if w else 1; thrown=len(ch)>1; last=ch[-1]
        for c,w2 in tk:
            k=w2 or 'B'; outs.setdefault(k,(BASE[k],c if len(c)>1 or c==ch else last+c)); last=c[-1]
    if bad and not err: err='h' if eh(bad) else ('c' if re.search(r'E2',bad) else 'o')
    return first,int(bool(thrown)),f,outs,hit,err
CTL=[('52(3)/FO/G.2-3;1-2;B-1',4,1,5,1,''),('12(3)3/GDP/G.2-3;1-2',4,1,1,2,''),('64(1)3/GDP/G.3-H;2-3',2,1,6,2,''),('5(2)3/GDP/G.3-H;1-2',3,0,5,2,''),('53/G.3-H;2-3;1-2',1,1,5,1,''),('3/G.3-H;2-3;1-2',1,0,3,1,''),('E5/TH/G.3-H;2-3;1-2;B-1',1,1,5,0,'o'),('E5/THH/G.3-H;2-3;1-2;B-1',4,1,5,0,'h'),('6E2/G.3-H;2-3;1-2;B-1',4,1,6,0,'h'),('E4/G.3-H;2-3;1-2;B-1',0,1,4,0,'f'),('FC6/G.3XH(62);2-3;1-2;B-1',4,1,6,1,''),('FC5/G.3-H;2-3;1-2;B-1',-1,1,5,0,''),('FC5/G.3-H(E5/THH);2-3;1-2;B-1',4,1,5,0,'h'),('S5/G.3-H;2-3;1-2',0,1,5,0,''),('2(3)/FO/G.2-3;1-2;B-1',4,0,2,1,''),('2(3)3/GDP/G.2-3;1-2',4,0,2,2,''),('52(3)/FO/G.2-3;1-2;B-2(E2/TH)',4,1,5,1,'c'),('3(B)32(3)/GDP/G.2-3;1-2',1,0,3,2,''),('FC/G.3XH(1252);B-1',4,1,1,1,'')]
def ctl():
    ok=0
    for ev,*w in CTL:
        a,t,f,o,h,e=read(ev); g=[a,t,f,len(o),e]; ok+=g==w
        if g!=w: print('  wrong on made play',CTL.index((ev,*w)),g,w)
    print('CONTROL, made plays with known answers: %d of %d given back'%(ok,len(CTL))); return ok==len(CTL)
C='game_pk game_date home_team at_bat_number inning inning_topbot batter on_1b on_2b on_3b outs_when_up events des game_type launch_speed launch_angle hc_x hc_y hit_location bat_score fld_score post_bat_score stand'.split()
def sv(f): return pd.read_csv(f,usecols=C,low_memory=False,encoding='utf-8-sig')
def season(a):
    d,y=a; r=mod('r','r24-07b2o/retro.py'); T=mod('m','r24-07b2w/mlb638.py').TEAM; o=[]
    for f in sorted(glob.glob('%s/%d/*.EV?'%(d,y))):
        for L in open(f,encoding='latin-1'):
            c=L.rstrip('\r\n').split(',')
            if c[0]=='id': gid=c[1]; hf=None; info={}; pend=None
            elif c[0]=='info' and len(c)>2: info[c[1]]=c[2]
            elif c[0]=='radj': pend=int(c[2])
            elif c[0]=='play':
                hh=(int(c[1]),int(c[2])); ev=','.join(c[6:])
                if hh!=hf: hf=hh; occ=set(); outs=0; k=0
                if pend: occ.add(pend); pend=None
                if ev=='NP': continue
                try: end,bat=r.play(ev,occ)
                except ValueError: end,bat={q:q for q in occ},None
                e=clean(ev)
                if re.match(r'(?:\d|FC|E\d|S(?!B)|D(?!I)|T|H(?!P))',e) and not re.match(r'FLE|\d*E\d/TH$',e):
                    if info.get('gametype','regular')=='regular':
                        bu=bool(re.search(r'/B[GPLF]?(?:\d|/|\.|$|-|S|\+)|/SH',e)); row=[gid,T.get(info['hometeam'],info['hometeam']),hh[0],hh[1],k,sum(1<<(b-1) for b in occ),outs,bu,bool(re.search(r'/[LFP](?:\d|$|[DSM+\-./])',e.split('.')[0]))]
                        a_,t,fp,ou,h,er=read(e) if not e.startswith('H') else (0,0,0,{},1,''); ch=ou.get('3',(0,''))[1]; c2=ou.get('2',(0,''))[1]; rd=lambda s:int(len(s)>2 or len(set(s))<len(s))
                        o.append(row+[a_,t,fp,h,er,sum(v==0 for v in end.values())+(bat==0),end.get(3,-1),end.get(2,-1),-1 if bat is None else bat,ou.get('3',(0,''))[0],rd(ch),ou.get('2',(0,''))[0],rd(c2)])
                    k+=1
                outs+=sum(v==0 for v in end.values())+(bat==0); occ={v for v in list(end.values())+([bat] if bat else []) if v and v<4}
    return pd.DataFrame(o,columns='gid home inning h k occ outs bu air first thrown f hit err got e3 e2 eB x3 rd3 x2 rd2'.split())
if __name__=='__main__':
    if not ctl(): sys.exit('control failed')
    if sys.argv[-1]=='ctl': sys.exit()
    with Pool(4) as P: R=pd.concat(P.map(season,[('/root/w/retrosheet/seasons',y) for y in (2024,2025,2026)])); b=pd.concat(P.map(sv,sorted(glob.glob('/root/w/bip/bip-*.csv'))))
    b=b.drop_duplicates(['game_pk','at_bat_number']); b=b[(b.game_type=='R')].copy(); G=b.groupby(b.game_date.str[:4]).game_pk.nunique().to_dict(); print('MLB: games',G,'balls in play a game %.1f'%(len(b)/b.game_pk.nunique())); b=b[b.events!='catcher_interf'].sort_values(['game_pk','at_bat_number'])
    b['h']=(b.inning_topbot=='Bot')*1; b['occ']=b.on_1b.notna()*1+b.on_2b.notna()*2+b.on_3b.notna()*4; b['k']=b.groupby(['game_pk','inning','h']).cumcount(); w=b.des.fillna('').str.lower(); b['woh']=w.str.contains('out at home'); b['wbu']=w.str.contains(r'\bbunt'); b=b.drop(columns=['des'])
    R['date']=R.gid.str[3:7]+'-'+R.gid.str[7:9]+'-'+R.gid.str[9:11]; S={g:x.set_index(['inning','h','k'])[['occ','outs_when_up']] for g,x in b.groupby('game_pk')}; D=b.drop_duplicates('game_pk').groupby(['game_date','home_team']).game_pk.apply(list).to_dict(); out=[]; lost=0
    for g,x in R.groupby('gid'):
        y=x.set_index(['inning','h','k']).drop(columns=['gid','home','date']).rename(columns={'occ':'occ_r'}); best=None
        for q in D.get((x.date.iloc[0],x.home.iloc[0]),[]):
            j=S[q].join(y,how='inner'); a=(j.occ==j.occ_r)&(j.outs_when_up==j.outs)
            if best is None or a.mean()>best[0]: best=(a.mean(),q,j[a])
        if best is None or best[0]<.5: lost+=1; continue
        j=best[2].reset_index().drop(columns=['occ','occ_r','outs_when_up']); j['game_pk']=best[1]; out.append(j)
    z=b.merge(pd.concat(out),on=['game_pk','inning','h','k']); print('balls in play',len(b),'joined',len(z),'games lost',lost); z['bu']=z.bu|z.wbu; z[['game_pk','at_bat_number','bu']].to_pickle('/root/w/bunt639.pkl')
    z['y']=z.game_date.str[:4].astype(int); pd.to_pickle(G,'/root/w/g738.pkl'); i=(z.occ>=4)&(z.outs<2)&z.launch_angle.notna()&(z.launch_angle<=9)&z.hit_location.between(1,6)&(z.home_team!='COL'); q=z[i]; print('runner on third, 0 or 1 out, an infielder, launch 9 or under',len(q),'| bunts out',q.bu.sum(),'| in the air by the codes',(q.air&~q.bu).sum()); q=q[~q.bu&~q.air].copy(); q.to_pickle('/root/w/r738.pkl')
    f=z[z.occ.isin((1,3))&(z.outs<2)&(z.launch_angle<=9)&z.hit_location.between(1,6)&(z.home_team!='COL')&~z.bu&~z.air]; print('all safe on a choice beside first throws at a forced runner short of home: first alone %d, %d; first and second %d, %d'%tuple(v for o in (1,3) for g in [f[f.occ==o]] for v in ((g['first']==-1).sum(),g['first'].isin((2,3)).sum())))
    L=q[q.occ==7]; print('bases loaded',len(L),L.groupby('y').size().to_dict(),'| out at home on the force: words %d, codes %d, both %d'%(L.woh.sum(),(L.x3==4).sum(),(L.woh&(L.x3==4)).sum()),'| fielder alike %.1f'%(100*(L.f==L.hit_location)[L.f>0].mean()))
