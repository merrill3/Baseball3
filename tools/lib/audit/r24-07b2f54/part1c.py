# 7b2f54, 1a by state on the joined low balls had (Savant's own mark, its whole feet), 1c outs by Savant's own mark on every tracked play and on the low balls had.   python3 -I -W ignore part1c.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib54 import *
F=open(OUT+'part1c.txt','w'); t=T(); WN=['front','side','behind']; t['st']=-1; t['hit_']=t.out!=1
b=pd.concat([pd.read_csv(f,encoding='utf-8-sig',usecols='game_pk at_bat_number launch_speed hit_location game_year on_1b on_2b on_3b outs_when_up events'.split()) for f in sorted(glob.glob(W+'bip/bip-*.csv'))]).drop_duplicates(['game_pk','at_bat_number'],keep='last')
j=pd.read_pickle(W+'j52.pkl').merge(b,on=['game_pk','at_bat_number']); j=j[j.hit_location==j.pos].copy(); j['y']=j.game_year; j['man']=j.pos; j['ev']=j.launch_speed; j['bases']=j.on_1b.notna()*1+j.on_2b.notna()*2+j.on_3b.notna()*4; j['outs']=j.outs_when_up; j['st']=state(j); j['mark']=j.way.map({'In':0,'Lateral-3B':1,'Lateral-1B':1,'Back':2}); j['hit_']=j.events.isin(['single','double','triple','field_error'])
def sh(x):
    v=[x[x.y==y].mean_ if 0 else float(x[x.y==y].v.mean()) for y in (2024,2025,2026)]; p=x.v.mean(); return p,max((p*(1-p)/len(x))**.5,np.std(v,ddof=1)/3**.5),v
for nm,d in (('every tracked',t),('low, had',j)):
    for p,n in FOUR:
        o=[]
        for s,a,z in SP:
            for k in (0,1,2):
                x=d[(d.man==p)&(d.ev>=a)&(d.ev<z)&(d.mark==k)].assign(v=lambda q:~q.hit_.astype(bool)*1.)
                if len(x)>50: r=sh(x); print('outs %s %s %s %s n %d: %.1f (%s) e%.1f'%(nm,n,s,WN[k],len(x),100*r[0],' '.join('%.0f'%(100*i) for i in r[2]),100*r[1]),file=F); o.append('%s %s %.0f'%(s,WN[k],100*r[0]))
        print('outs',nm,n,' '.join(o))
for s,st in ((0,'nobody'),(1,'first<2'),(None,'all')):
    for p,n in FOUR:
        o=[]
        for c,a,z in SP:
            x=j[(j.man==p)&(j.ev>=a)&(j.ev<z)&((j.st==s) if s is not None else True)]; r=sh(x.assign(v=(x.mark==0)*1.)); q=lambda g:' '.join('%.0f'%i for i in np.nanpercentile(g.ft,(10,25,50,75,90)))
            print('marks %s %s %s n %d: front %.3f (%s) e%.3f side %.3f behind %.3f | feet all %s | front %s'%(st,n,c,len(x),r[0],' '.join('%.3f'%i for i in r[2]),r[1],(x.mark==1).mean(),(x.mark==2).mean(),q(x),q(x[x.mark==0])),file=F); o.append('%.3f e%.3f ft %.0f'%(r[0],r[1],np.nanpercentile(x.ft[x.mark==0],50)))
        print('front, low had',st,n,' | '.join(o))
