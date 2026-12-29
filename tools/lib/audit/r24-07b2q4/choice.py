# 7b2q4: where MLB's choices with an error and batters to second on a throw come from: all balls in play.   python3 -I -W ignore choice.py > out/choice.txt
import pandas as pd,glob
c='game_pk at_bat_number events des launch_angle hit_location on_1b on_2b on_3b outs_when_up'.split(); b=pd.concat([pd.read_csv(f,usecols=c,low_memory=False,encoding='utf-8-sig') for f in glob.glob('/root/w/bip/bip-*.csv')]).drop_duplicates(['game_pk','at_bat_number']).reset_index(drop=True); b['b']=b.des.fillna('').str.contains(r'\bbunt'); b['e']=b.des.fillna('').str.contains(' error')
f=b[b.events.eq('fielders_choice')]; print('fielders_choice (nobody out) a season %.0f, with an error in the words %.0f'%(len(f)/3,f.e.sum()/3))
o=b.on_1b.notna()*1+b.on_2b.notna()*2+b.on_3b.notna()*4; b['occ']=o
for n,x in (('with an error',f[f.e]),('no error',f[~f.e])): x=b.loc[x.index]; print(n,'by men on (1 first, 2 second, 4 third), a season:',(x.occ.value_counts()/3).round(0).to_dict(),'| bunts %.0f | two out %.0f'%(x.b.sum()/3,(x.outs_when_up==2).sum()/3))
r=b[b.events.isin(['fielders_choice','field_error','fielders_choice_out','field_out'])&b.e&b.occ.isin((2,4,5,6))&~b.b&(b.launch_angle<=9)&b.hit_location.between(1,6)]; print('low infield balls with a man not forced and an error, by event, a season:',(r.events.value_counts()/3).round(0).to_dict())
