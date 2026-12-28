#!/bin/sh
# 571: one candidate tossed: g4 + BALL.x71.   sh toss71.sh NAME '{"hook":1}' [DRAWS]     -> /root/w9/q71-NAME.pkl
cd "$(dirname "$0")"; mkdir -p /root/w9/a71; A=/root/w9/a71/$1.json; node -e 'const fs=require("fs"),j=JSON.parse(fs.readFileSync("../r24-07b2h4/arms/g4.json"));j["BALL.x71"]=JSON.parse(process.argv[2]);fs.writeFileSync(process.argv[1],JSON.stringify(j))' $A "$2"
for i in 0 1 2 3; do LOW=1 node field71.js ${COPY:-/root/w/copy71} $A /root/w9/hits.f32 /root/w9/t/x71-$1.$i $i 4 ${3:-4} & done; wait; cat /root/w9/t/x71-$1.[0-3] > /root/w9/t/x71-$1.f32; rm /root/w9/t/x71-$1.[0-3]
python3 -W ignore -c "
import sys; sys.path.insert(0,'../r24-07b2r4')
from clock import *; q=plays('x71-$1',('b2','b3','s13','s2h','d1h')); q.to_pickle('/root/w9/q71-$1.pkl'); print('$1',len(q))"; rm /root/w9/t/x71-$1.f32
