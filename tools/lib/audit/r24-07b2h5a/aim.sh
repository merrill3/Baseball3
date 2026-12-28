#!/bin/sh
# 7b2h5a (584, part 7): how far the bench's aim (583) touches the chops: the same error laid on once more, 3.1 degrees sd (7 ft at 130 ft).   sh aim.sh ARM ..   -> /root/w/t/ARM-aim.f32
H=$(cd "$(dirname "$0")" && pwd); python3 -I -c "
import numpy as np
x=np.fromfile('/root/w/q.f32','f4').reshape(-1,7); x[:,2]=np.clip(x[:,2]+np.random.default_rng(84).normal(0,3.1,len(x)),-45.2,45.2); x.tofile('/root/w/qaim.f32')"
for a in "$@"; do seq 0 3 | xargs -P 4 -I{} node $H/../r24-07b2f6/toss66.js /root/w/c69 $H/arms/$a.json /root/w/qaim.f32 /root/w/t/$a-aim.{} {} 4 1; cat /root/w/t/$a-aim.[0-3] > /root/w/t/$a-aim.f32; rm /root/w/t/$a-aim.[0-3]; done
