#!/bin/sh
# 7b2f2b: a scratch copy of the engine that hands out the outfield's own parts (nothing in them changed).   sh copy.sh COPY
set -e; C=$1; R=$(cd "$(dirname "$0")/../../../.." && pwd); mkdir -p $C/tools/lib/audit; cp -r $R/js $R/index.html $C/; cp $R/tools/*.js $C/tools/; cp $R/tools/lib/*.js $C/tools/lib/; cp $R/tools/lib/audit/*.js $C/tools/lib/audit/
python3 - $C/js/core/ball.js <<'P'
import sys; p=sys.argv[1]; s=open(p).read(); a="    throwTime: throwTime\n"; assert s.count(a)==1
open(p,'w').write(s.replace(a,"    throwTime: throwTime, defense: defense, offense: offense, firstToBall: firstToBall, reachT: reachT, wayT: wayT, runDist: runDist, cover: cover, bestCatch: bestCatch, unsure: unsure, arrive: arrive, spread: spread\n"))
P
