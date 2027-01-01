#!/bin/sh
# 7b2f43 (712): c40 with one paper-only hook: B3.KP43 = { k, n: 0 } (set by rec43.js, never by an arm) multiplies the forward speed the first bounce leaves.   sh copy43.sh /root/w/c40 /root/w/c43
case "$(realpath -m $2)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
rm -rf $2; cp -r $1 $2; python3 - $2/js/core/ball.js <<'P'
import sys
p=sys.argv[1]; s=open(p).read(); a="    const on = vr - d - Math.sign(vr) * Math.min(loss * up * vh, Math.abs(vr) / 2), spun"; assert s.count(a)==1
open(p,'w').write(s.replace(a,"    let on = vr - d - Math.sign(vr) * Math.min(loss * up * vh, Math.abs(vr) / 2); const KP = B3.KP43; if (KP && KP.n++ === 0) on *= KP.k; const spun"))
P
