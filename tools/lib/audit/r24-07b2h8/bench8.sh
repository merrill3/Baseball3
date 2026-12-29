#!/bin/sh
# 7b2h8: the bench from the data on: 584's scratch copy with this step's words (/root/w/c8), its tosser for chops alone (toss8.js there), the batters' own speeds beside q.f32 (sp.f32; 0: not known, the league's 27.5).   sh bench8.sh   (after r24-07b2f/fetch.sh bip oaa pos, the sprint pages of fetch6.sh for 2024 to 2026, r24-07b2h-ground/prep.sh)
set -e; H=$(cd "$(dirname "$0")" && pwd); C=/root/w/c8; sh $H/../r24-07b2h5a/copy84.sh $C; python3 -I $H/word8.py $C/js/core/ball.js; python3 -I $H/mk8.py $H/../r24-07b2f6/toss66.js $C/toss8.js
python3 -I -c "
import pandas as pd,numpy as np
q=pd.read_pickle('/root/w/q.pkl'); s=pd.concat([pd.read_csv('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig').assign(y=y) for y in (2024,2025,2026)])[['player_id','y','sprint_speed']].drop_duplicates(['player_id','y'])
v=q[['batter','y']].merge(s,how='left',left_on=['batter','y'],right_on=['player_id','y']).sprint_speed; assert len(v)==len(q); v.fillna(0).values.astype('f4').tofile('/root/w/sp.f32'); print('batters with a speed: %.3f'%v.notna().mean())"
