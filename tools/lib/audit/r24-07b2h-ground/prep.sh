#!/bin/sh
# 7b2h (553): MLB's tables for this step, after r24-07b2f/fetch.sh bip oaa pos, r24-07b2f2b/fetch.sh and fetch6.sh.   sh prep.sh
set -e; cd "$(dirname "$0")"; ln -sf "$(cd ../r24-07b2f/ && pwd)" /root/w/.f 2>/dev/null || true
python3 -I ../r24-07b2f2/prep.py &
python3 -I ../r24-07b2f/oaaprep.py &
python3 -I ../r24-07b2f/join.py &
wait
# low.py wants the bat's readings from every pitch file (m.pkl); this step uses only exit speed, launch and the climb (prep43.py takes it from b.pkl), so an empty one stands in
python3 -I -c "
import pandas as pd
d=pd.DataFrame({c:pd.Series(dtype='f8') for c in 'game_pk batter pitcher ev la hc_x ad aa ins z hin bat_speed release_speed'.split()}); d['fair']=pd.Series(dtype=bool); d.to_pickle('/root/w/m.pkl')"
python3 -I -W ignore ../r24-07b2a2/low.py; python3 -I -W ignore ../r24-07b2f-reach/prep43.py
node ../r24-07b2f-reach/times.js arms/c1.json /root/w/time.json; python3 -I -c "
import json,numpy as np,pickle; d=json.load(open('/root/w/time.json')); pickle.dump({k:np.array(v,float) for k,v in d.items()},open('/root/w/time.pkl','wb'))"
