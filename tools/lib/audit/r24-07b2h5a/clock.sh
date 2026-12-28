#!/bin/sh
# 7b2h5a (584): each arm's own clock (574's times67.js) for lib66.py: /root/w/time-ARM.pkl.   sh clock.sh ARM ..
H=$(cd "$(dirname "$0")" && pwd); for a in "$@"; do node $H/../r24-07b2f6/times67.js $H/arms/$a.json /root/w/time-$a.json /root/w/c69; python3 -I -c "import json,pandas as pd,numpy as np; a='/root/w/time-$a'; d=json.load(open(a+'.json')); pd.to_pickle({k:np.array(v,float) for k,v in d.items()},a+'.pkl')"; done
