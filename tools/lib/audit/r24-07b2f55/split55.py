# 7b2f55: the page's home-to-first beside the running-splits page's seconds "since hit" at 90 ft, the same batter and year
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib55 import *
p=Out('split.txt'); L=[]
for y in (2024,2025,2026): s=pd.read_csv(W+'pg/split-%d.csv'%y,encoding='utf-8-sig',usecols=['player_id','seconds_since_hit_090']).groupby('player_id',as_index=False).mean(); s['y']=y; L.append(s)
j=sprint().merge(pd.concat(L).rename(columns={'player_id':'batter','seconds_since_hit_090':'s90'}),on=['batter','y']).dropna(); g=j.tb-j.s90
p('batter-years %d: home-to-first less seconds since hit at 90 ft: %s, mean %.3f, correlation %.3f; each: %s | %s'%(len(j),pc(g,None,'%.3f'),g.mean(),np.corrcoef(j.tb,j.s90)[0,1],pc(j.tb),pc(j.s90)))
