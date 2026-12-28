#!/bin/sh
# 7b2r4 (561): field61.js on four processes.   sh toss61.sh NAME ARM.json [DRAWS] [IN.f32]     -> /root/w9/t/NAME.f32   (PLAIN=1: no draws)
cd "$(dirname "$0")"; for i in 0 1 2 3; do node field61.js ${COPY:-/root/w/copy61} $2 ${4:-/root/w9/hits.f32} /root/w9/t/$1.$i $i 4 ${3:-4} & done; wait; cat /root/w9/t/$1.[0-3] > /root/w9/t/$1.f32; rm /root/w9/t/$1.[0-3]; ls -la /root/w9/t/$1.f32
