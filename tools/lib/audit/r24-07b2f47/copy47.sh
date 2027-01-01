#!/bin/sh
# 7b2f47 (716): a new scratch copy after ../r24-07b2f40/copy40.sh. One lever, off when a number (not a draw more).   sh copy47.sh /root/w/c40 /root/w/c47
# BALL.misplay.four.err may be {1B, 2B, 3B, SS}: the share of each man's misplays (that cost the out at first) scored an error.
case "$(realpath -m $2)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
set -e; rm -rf $2; cp -r $1 $2; python3 - $2/js/core/ball.js <<'P'
import sys
p=sys.argv[1]; s=open(p).read(); a="ev: M.four.ev, err: M.four.err, time: M.time }"; assert s.count(a)==1
open(p,'w').write(s.replace(a,"ev: M.four.ev, err: typeof M.four.err === 'object' ? M.four.err[fd.pos] : M.four.err, time: M.time }"))
P
grep -c "typeof M.four.err" $2/js/core/ball.js
