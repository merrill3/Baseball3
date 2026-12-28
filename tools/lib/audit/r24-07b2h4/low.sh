#!/bin/sh
# 7b2h4 (565): MLB's low balls through the whole field on the built code (/root/w/new4: r24-07b2f2b/copy.sh), DRAWS draws a ball, to /root/w/t/NAME.f32.   sh low.sh DRAWS ARM NAME
H=$(cd "$(dirname "$0")" && pwd); seq 0 3 | xargs -P 4 -I{} node $H/../r24-07b2f-reach/toss43.js /root/w/new4 $H/arms/$2.json /root/w/q.f32 /root/w/t/$3.{} {} 4 $1; cat /root/w/t/$3.[0-3] > /root/w/t/$3.f32; rm /root/w/t/$3.[0-3]
