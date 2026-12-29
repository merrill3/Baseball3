#!/bin/sh
# 7b2f9 (report 651): Savant's tracked plays listed by BATTER (the same oaa-data page, type=Batter): each play with its batter's number, which the fielders' lists lack. Into /root/w/oab, never committed. Files there are kept.   sh fetchb.sh        (needs /root/w/b.pkl for the list of batters)
W=${W:-/root/w}; export W; mkdir -p $W/oab
if [ "$1" = _b ]; then o=$W/oab/$2-$3.json; [ -s $o ] && exit 0
  for i in 1 2 3; do curl -sL -m 100 -A Mozilla/5.0 -o $o.t "https://baseballsavant.mlb.com/visuals/oaa-data?type=Batter&playerId=$3&startYear=$2&endYear=$2" && [ "$(head -c 1 $o.t)" = '[' ] && mv $o.t $o && exit 0; sleep 3; done; rm -f $o.t; echo "missing: $2 $3"; exit 0; fi
python3 -I -c "
import pandas as pd
b=pd.read_pickle('$W/b.pkl'); print('\n'.join('%d %d'%k for k in b.groupby(['y','batter']).size().index))" | xargs -P 6 -L1 sh "$0" _b; echo "batters: $(ls $W/oab | grep -c json$) files"
