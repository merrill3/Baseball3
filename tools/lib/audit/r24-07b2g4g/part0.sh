#!/bin/sh
# 7b2g4g (752) part 0: 749's own reader on the new recording, and the swings against the game's log.
H=$(cd "$(dirname "$0")" && pwd); python3 -I -B -W ignore $H/../r24-07b2g4e/part0.py > $H/out/part0.txt; diff $H/../r24-07b2g4e/out/part0.txt $H/out/part0.txt && echo "749's part 0: the same to the digit"
python3 -I -B - <<'P'
import json,numpy as np
for s in (631,632,633,634):
    c=json.load(open('/root/w/s749/joined3-%d.json'%s)); a=np.fromfile('/root/w/s749/joined3-%d.sw.f32'%s,'f4').reshape(-1,46); t=np.fromfile('/root/w/s749/joined3-%d.f32'%s,'f4').reshape(-1,41); b=a[a[:,0]>0][:,:41]
    print(s,'games',c['games'],'swings by log',c['swings'],'rows',len(a),'without a row',c['unmatched'],'(interference',c['r'].get('I',0),') | misses',c['r']['S'],int((a[:,0]==0).sum()),'| mismatched',c['tip'],'| touched rows the same as the 41-column file:',np.array_equal(b,t,equal_nan=True))
P
