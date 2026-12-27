#!/bin/sh
# 7b2f2: a scratch copy of the engine for tosses only, where an outfielder is `s` seconds late with a low ball he picks up by a line: BALL.lineLate [s, from, width] (degrees from center; whole at from + width). A measure of the gap in seconds, not a mend: it has no cause behind it.   sh late.sh COPY ; COPY=COPY sh toss.sh d08 arms/d08.json
set -e; C=$1; R=$(cd "$(dirname "$0")/../../../.." && pwd); mkdir -p $C/tools/lib/audit; cp -r $R/js $R/index.html $C/; cp $R/tools/*.js $C/tools/; cp $R/tools/lib/*.js $C/tools/lib/; cp $R/tools/lib/audit/*.js $C/tools/lib/audit/
python3 - $C/js/core/ball.js <<'P'
import sys; p=sys.argv[1]; s=open(p).read(); a="const ready = tp + B.gather + fd.xfer - (charged ? B.chargeGain : 0);"; assert s.count(a)==1
open(p,'w').write(s.replace(a,"const LD = B.lineLate, late = LD && OUTF[fd.pos] && c.la < 14 ? LD[0] * Math.min(1, Math.max(0, (Math.abs(dir) - LD[1]) / LD[2])) : 0;\n    const ready = tp + late + B.gather + fd.xfer - (charged ? B.chargeGain : 0);"))
P
