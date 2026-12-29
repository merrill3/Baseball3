# 7b2s: every pitch thrown to a batter with a man on first under two out, from Retrosheet's strings, a row each: going or not, what became of it, the situation. Writes /root/w/s/p.pkl.
#   python3 -I -W ignore pitches.py > out/pitches.txt      (after ../r24-07b2z/who.py)
#   res: ball, called, miss (swing and miss, foul tip), foul, play, hbp. ev2: a steal of second or a man caught there on the row's last pitch.
import pandas as pd,numpy as np,re
RES={**dict.fromkeys('BIP','ball'),**dict.fromkeys('C','called'),**dict.fromkeys('SMQTO','miss'),**dict.fromkeys('FRL','foul'),**dict.fromkeys('XY','play'),'H':'hbp','K':'called','U':'unknown'}
SKIP='*+.123NVA'
def walk(old,new):
    b=k=0; o=[]; go=False; n=len(old) if new.startswith(old) else 0
    for j,c in enumerate(new):
        if c=='>': go=True; continue
        if c in SKIP:
            if c=='V': b+=1
            if c=='A': k+=1
            continue
        r=RES.get(c,'unknown')
        if j>=n: o.append([b,k,go,r,c])
        if r=='ball': b+=1
        elif r in('called','miss'): k+=1
        elif r=='foul': k=min(k+1,2)
        go=False
    return o
if __name__=='__main__':
    W=pd.read_pickle('/root/w/who.pkl'); W['row']=np.arange(len(W)); W['e']=W.ev.str.replace(r'[!?#]','',regex=True)
    print('plays',len(W),'with no string',W[~W.ev.str.startswith('NP')].pit.eq('').groupby(W.y).mean().round(4).to_dict())
    print('characters, of 1,000 rows, by year:'); import collections
    for y,g in W.groupby('y'): c=collections.Counter(''.join(g.pit)); print(' ',y,' '.join('%s %.1f'%(a,1000*n/len(g)) for a,n in sorted(c.items(),key=lambda x:-x[1])))
    W['club']=np.where(W.h==1,W.home,W.vis); W['opp']=np.where(W.h==1,W.vis,W.home)
    W['pa']=((W.gid!=W.gid.shift())|(W.inn!=W.inn.shift())|(W.h!=W.h.shift())|(W.bat!=W.bat.shift())|(W.bend.shift()!=-1)).cumsum(); W['old']=W.groupby('pa').pit.shift().fillna('')
    s2=W.e.str.contains(r'(?:^|[+;])(?:SB2|CS2)'); print('steals of second and men caught there (picked off apart)',int(s2.sum()))
    st=W[((W.occ&1)==1)&(W.outs<2)]; r=[]
    for t in st.itertuples(index=False):
        q=walk(t.old,t.pit)
        for i,(b,k,g,x,c) in enumerate(q): r.append((t.row,i==len(q)-1,b,k,int(g),x,c))
    p=pd.DataFrame(r,columns='row last balls strikes go res ch'.split()).merge(W[['row','y','gid','home','club','opp','inn','h','occ','outs','lead','w1','w2','bat','p','e','bend']],on='row')
    p['s2']=p['last']&p.e.str.contains(r'(?:^|[+;])(?:SB2|CS2)'); p['s3']=p['last']&p.e.str.contains(r'(?:^|[+;])(?:SB3|CS3)')&~p.s2; p['full']=(p.balls==3)&(p.strikes==2); p.to_pickle('/root/w/s/p.pkl')
    print('pitches',len(p),'odd counts',int(((p.balls>3)|(p.strikes>2)).sum())); print('results',p.res.value_counts().to_dict())
    print('\nHOW GOOD THE MARK IS: steals of second (men caught too), man on first under two out: that pitch marked, of 100')
    q=p[p.s2]; f=lambda g:'%5.1f [%d]'%(100*g.go.mean(),len(g))
    print('  all',f(q),'| years',' '.join(f(g) for _,g in q.groupby('y')),'| safe',f(q[q.e.str.contains('SB2')]),'out',f(q[q.e.str.contains('CS2')]),'| on a strikeout or walk',f(q[q.e.str.match('[KWI]')]),'| full count',f(q[q.full]))
    h=q.groupby('home').go.mean()*100; print('  by home park, 10th 50th 90th, least, most:',np.percentile(h,[10,50,90]).round(1),h.min().round(1),h.max().round(1))
    g=p[p.go==1]; print('  marked pitches by what they were:',(100*g.res.value_counts(normalize=True)).round(1).to_dict()); t=g[g.res.isin(['ball','called'])&~g.full]; print('  marked and taken, not full:',len(t),'of them a steal of second or a man caught, of 100: %.1f; of third %.1f; else (no event: %.1f; picked, wild or other)'%(100*t.s2.mean(),100*t.s3.mean(),100*(~t['last']).mean()))
