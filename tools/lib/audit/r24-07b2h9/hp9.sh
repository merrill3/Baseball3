#!/bin/sh
# 7b2h9: Savant's positioning pages by batter (every plate appearance's start of each fielder, 10 ft squares), all three seasons, batter-seasons of 100 balls in play or more from a side, into /root/w/hp (never committed).   sh hp9.sh
W=${W:-/root/w}; export W; mkdir -p $W/hp; python3 -I -c "
import pandas as pd
b=pd.read_pickle('$W/b.pkl'); g=b.groupby(['y','batter','stand']).size(); print('\n'.join('%d %d %s'%k for k in g[g>=100].index))" | xargs -P 6 -L1 sh "$(dirname "$0")/../r24-07b2f/fetch.sh" _hp; echo "hp: $(ls $W/hp | grep -c json$)"
