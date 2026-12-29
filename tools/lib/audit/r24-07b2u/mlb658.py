# 7b2u: MLB's side, 2024 to 2026, from Retrosheet's codes. Writes /root/w/M.pkl: P (a row a pitch with a man on), C (a chance by plate appearance), T (a try). Counts only are printed.   python3 -I -W ignore mlb658.py
#   After r24-07b2z/who.py and chances.py (/root/w/who.pkl, ids.pkl) and /root/w/sprint-YEAR.csv.
#   (The information used here was obtained free of charge from and is copyrighted by Retrosheet, www.retrosheet.org.)
import pandas as pd,numpy as np,glob,re,pickle
W=pd.read_pickle('/root/w/who.pkl'); M=pd.read_pickle('/root/w/ids.pkl'); W['ev']=W.ev.str.replace(r'[!?#]','',regex=True)
W['pa']=((W.gid!=W.gid.shift())|(W.inn!=W.inn.shift())|(W.h!=W.h.shift())|(W.bat!=W.bat.shift())|(W.bend.shift()!=-1)).cumsum(); W['old']=W.groupby('pa').pit.shift().fillna(''); W['first']=W.pa!=W.pa.shift()
ros=pd.concat([pd.read_csv(f,header=None,names='id l f b t tm pos'.split()) for f in glob.glob('/home/user/chadwickbureau/retrosheet/seasons/202[456]/*.ROS')]).drop_duplicates('id').set_index('id'); hand=(ros.t=='L')*1
sp={}
for y in (2024,2025,2026):
    a=pd.read_csv('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig')
    for i,v in zip(a.player_id,a.sprint_speed): sp[int(i),y]=v
def speed(w,y):
    i=M.get(w)
    if i is None or i!=i: return np.nan
    for q in (y,y-1,y+1,y-2,y+2):
        if (int(i),q) in sp: return sp[int(i),q]
    return np.nan
STR=set('ACFKLMOQRST'); BALL=set('BIPV'); NOT=set('AVI'); PIT=set('ABCFHIKLMOPQRSTVXY')
P=[];C=[];T=[];odd=0; vs={}
def v(w,y):
    if (w,y) not in vs: vs[w,y]=speed(w,y)
    return vs[w,y]
for r in W.itertuples(index=False):
    if not r.occ and not r.pit: continue
    w=(r.w1,r.w2,r.w3); s=r.pit; n0=len(r.old) if s.startswith(r.old) else 0; b=k=0; go=star=False; tk=[]; last=None; over=0
    for j,c in enumerate(s):
        if c=='>': go=True; continue
        if c=='*': star=True; continue
        if c in '123':
            if s[j-1:j]!='+': over+=1
            if j>=n0: last=('throw',b,k,c,s[j-1:j]=='+',over)
            continue
        if c not in PIT: continue
        if j>=n0: tk.append((b,k,c,go,star,over)); last=('pitch',b,k,c,star,over)
        if c in BALL: b+=1
        elif c in STR: k=min(k+1,2)
        go=star=False
    club=r.home if r.h==1 else r.vis; opp=r.vis if r.h==1 else r.home; V=[v(x,r.y) if x else np.nan for x in w]; com=(r.y,r.gid,club,opp,r.p,hand.get(r.p,0),r.inn,r.outs,r.lead,r.occ,*w,*V,r.pa)
    if not r.occ: continue
    if r.first:
        for q in (0,1,2):
            if r.occ>>q&1 and (q==2 or not r.occ>>(q+1)&1): C.append((*com,q+1,w[q],V[q]))
    codes=re.findall(r'(?:^|[+;])(SB|CS|POCS)([23H])((?:\([^()]*\))*)',r.ev.split('.')[0]); po=re.findall(r'(?:^|[+;])PO([123])((?:\([^()]*\))*)',r.ev.split('.')[0]); di='DI' in re.split(r'[.(]',r.ev)[0]
    L=last if last and (tk or last[0]=='throw') and not (last[0]=='pitch' and not tk) else None
    for i,t in enumerate(tk):
        if t[2] in NOT: continue
        e=i==len(tk)-1 and L is not None and L[0]=='pitch'
        fate='-'
        if e:
            h=r.ev; fate='steal' if codes else 'indiff' if di else 'met' if t[2] in 'XY' else 'walk' if re.match(r'(W(?!P)|IW)',h) else 'hbp' if t[2]=='H' else 'wild' if re.search(r'WP|PB',h) else 'strikeout' if h[0]=='K' else 'pickoff' if po else 'other'
        elif t[2] in 'FLOR': fate='foul'
        P.append((*com,t[0],t[1],int(t[3]),int(t[4]),t[5],t[2],fate))
    if not codes and not po and not di: continue
    E=(r.e1,r.e2,r.e3); two=len({c[1] for c in codes})>1 or any((c[0]!='SB' and c[1]=='3' and E[0]==2) or (c[0]!='SB' and c[1]=='H' and E[1]==3) for c in codes); behind=sum(1 for q in range(3) if E[q]==0 and not any({'2':0,'3':1,'H':2}[c[1]]==q for c in codes) and not any(int(p[0])-1==q for p in po))
    for a,to,br in codes:
        q={'2':0,'3':1,'H':2}[to]
        if not w[q]: odd+=1
        T.append((*com,q+1,w[q],V[q],int(a!='SB' and 'E' not in br),a,int(two),int(a=='POCS' or (L is not None and L[0]=='throw')),int(L is not None and L[0]=='pitch' and bool(L[4])),int(bool(re.search('WP|PB',r.ev))),int(a=='SB' and E[q]==0),behind,*(L[1:3] if L else (-1,-1)),int(L is not None and L[0]=='pitch'),r.ev[0]=='K',int(r.first),int('/TH' in r.ev or 'E2' in r.ev),(L[5] if L else -1)))
    for q,br in po:
        q=int(q)-1; T.append((*com,q+1,w[q],V[q],int('E' not in br),'PO',0,1,0,0,0,behind,*(L[1:3] if L else (-1,-1)),0,0,int(r.first),int('E' in br),-1))
    if di: T.append((*com,1 if E[0]>1 else 2,'',np.nan,0,'DI',0,0,0,0,0,0,*(L[1:3] if L else (-1,-1)),1,0,int(r.first),0,-1))
A='y gid club opp p left inn outs lead occ r1 r2 r3 v1 v2 v3 pa'.split()
P=pd.DataFrame(P,columns=A+'b s go star over ch fate'.split()); C=pd.DataFrame(C,columns=A+'base who v'.split()); T=pd.DataFrame(T,columns=A+'base who v out code two pick dirt wild more behind b s onpitch k first bad over'.split())
C=C.merge(T[T.code.isin(['SB','CS','POCS'])].groupby(['pa','base','who']).agg(tr=('out','size'),o=('out','max')).reset_index(),how='left',on=['pa','base','who']); C['tr']=(C.tr>0)*1; C['o']=C.o.fillna(0)
pickle.dump(dict(P=P,C=C,T=T),open('/root/w/M.pkl','wb'))
print('pitches with a man on',len(P),'chances',C.groupby('base').size().to_dict(),'codes',T.code.value_counts().to_dict(),'no man on the base',odd,'speed unknown, of 100 chances of second %.1f'%(100*C[C.base==1].v.isna().mean()))
print('games',W.groupby('y').gid.nunique().to_dict(),'by base and code',T.groupby(['base','code']).size().to_dict())
