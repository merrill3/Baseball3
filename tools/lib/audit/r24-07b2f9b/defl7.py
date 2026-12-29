# 7b2f9 (651a): balls off an infielder's glove that an outfielder picked up: who holds them on each side. hit_location names the first to touch, so my "through" left them out for MLB; ours counts them as through. Counts only, no play text printed.   python3 -I -W ignore defl7.py MAKE ; then dir7.py with DEFL=1
import pandas as pd,numpy as np,glob
D=pd.concat([pd.read_csv(f,usecols=['game_pk','at_bat_number','des','events'],encoding='utf-8-sig') for f in glob.glob('/root/w/bip/bip-*.csv')]).dropna(subset=['events']).drop_duplicates(['game_pk','at_bat_number'],keep='last')
D['of']=D.des.fillna('').str.contains(r'deflected by')&D.des.fillna('').str.extract(r'^(.*?)(?:, deflected by|\. )',expand=False).fillna('').str.contains(r'\bto (?:left|center|right) fielder')
b=pd.read_pickle('/root/w/bb.pkl'); b=b.join(D.set_index(['game_pk','at_bat_number']).of,on=['game_pk','at_bat_number']); b['of']=b.of.fillna(False).astype(bool); b[['of']].to_pickle('/root/w/defl.pkl')
l=b[(b.launch_angle<10)&b.launch_angle.notna()&b.mph.notna()&~b.bunt&(b.home_team!='COL')&(b.pos_>=1)]; j=pd.read_pickle('/root/w/jb.pkl').set_index('j'); l=l.assign(lp=j.pos.reindex(l.index),lh=j.hit.reindex(l.index)); f=l[l.of]
print('low balls %d; "deflected" in the words %d, picked up by an outfielder %d: %.1f of 1,000 (%s)'%(len(l),l.defl.sum(),len(f),1000*len(f)/len(l),' '.join('%.1f'%(1000*l[l.y==y].of.mean()) for y in (2024,2025,2026))))
print('of those: hit_location names (1..9):',f.pos_.value_counts().sort_index().to_dict(),'; hits %.1f of 100'%(100*(f.hit>0).mean()))
g=f[f.pos_.between(3,6)]; print('touched by an infielder %d: on an infielder\'s list %.1f of 100; the listed man is the one who touched it %.1f of 100 of those'%(len(g),100*g.lp.notna().mean(),100*(g.lp==g.pos_)[g.lp.notna()].mean()))
g=f[f.pos_==1]; print('touched by the pitcher %d: on an infielder\'s list %.1f of 100'%(len(g),100*g.lp.notna().mean()))
