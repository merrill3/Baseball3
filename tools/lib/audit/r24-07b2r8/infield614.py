# 7b2r8: infield hits of 1,000 low balls (under 9.5 degrees, no bunts), an infielder ended with it: MLB by the play's words (who has it after "singles .. to"), Denver out; ours by the engine's record (.ev), every park.   from infield614 import *
import pandas as pd,numpy as np,glob,json,os
BD=[0,60,70,80,90,100,130]; WH=['pitcher','catcher','first','second','third','shortstop']; PO=dict(zip(['P','C','1B','2B','3B','SS'],WH)); LB=['under 60','60 to 70','70 to 80','80 to 90','90 to 100','100 up']
def mlb():
    d=pd.concat([pd.read_csv(f,usecols=['game_pk','at_bat_number','events','des','launch_angle','launch_speed','hit_location','home_team','game_type','game_year'],low_memory=False) for f in glob.glob('/root/w/bip/*.csv')]).drop_duplicates(['game_pk','at_bat_number']); d=d[(d.game_type=='R')&(d.home_team!='COL')&~d.des.fillna('').str.contains(r'\bbunt',case=False)&(d.launch_angle<9.5)].copy()
    s=(d.events=='single')&(d.hit_location<=6); w=d.des.str.extract(r'singles.*? to (left|center|right|first|second|third|shortstop|pitcher|catcher)\b')[0]; w=w.where(w.notna(),d.hit_location.map(dict(zip(range(1,7),['pitcher','catcher','first','second','third','shortstop']))))
    d['who']=w.where(s); d['past']=s&d.who.isin(['left','center','right']); d['inf']=s&~d.past; d['touch']=s; d['ev']=d.launch_speed; return d
def ours(a,s,D):
    o=[]
    for l in open('%s/%s-%d.ev'%(D,a,s)):
        if l.startswith('{"k":"x"'):
            d=json.loads(l)
            if not d['foul'] and d['la']<9.5 and d['bb']!='bunt': o.append((d['ev'],d['code']=='1B' and d['fd'] in PO,PO.get(d['fd'])))
    d=pd.DataFrame(o,columns=['ev','inf','who']); return d
def rows(d): n=len(d); i=d[d.inf]; b=pd.cut(d.ev,BD,right=False,labels=LB); r={'all':1000*len(i)/n}; r.update({w:1000*(i.who==w).sum()/n for w in WH}); r.update({l:1000*d[b==l].inf.mean() for l in LB}); r.update({'share '+l:100*(b==l).mean() for l in LB}); return r
