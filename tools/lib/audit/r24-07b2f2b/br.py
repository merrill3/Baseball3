# 7b2f2b: Savant's extra-bases plays (fetch.sh) as one table: /root/w/brall.pkl.   python3 -I br.py
import pandas as pd,json,glob,os
R=[]
for f in glob.glob('/root/w/br/*.json'):
    for x in json.load(open(f))['data']: R.append((x['game_date'],x['entity_id'],x['base_out_text'],x['runner_runs'],x['fielder_runs'],x['is_att_xb'],x['is_success_xb'],x['result'],x['play_id']))
d=pd.DataFrame(R,columns='game_date batter sit rr fr att ok res play'.split()).drop_duplicates(['play','batter','sit']); d.to_pickle('/root/w/brall.pkl'); print(len(glob.glob('/root/w/br/*.json')),'files',len(d)); print(d.groupby('sit').agg(n=('att','size'),att=('att','mean'),ok=('ok','mean')).round(3).to_string())
