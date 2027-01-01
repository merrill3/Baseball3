#!/bin/sh
# 7b2f46 (715): c44 with one more recorder, S46: for the man on first, second, third: the thrower's release, his throw's flight, the covering man's seconds from contact, his reaction, who he is (0 P .. 5 SS), his feet to the bag. No lever, no draw.   sh copy46.sh /root/w/c44 /root/w/c46
case "$(realpath -m $2)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
set -e; rm -rf $2; cp -r $1 $2; python3 - $2/js/core/ball.js <<'P'
import sys
p=sys.argv[1]; s=open(p).read(); a="    let free = { t: tc, at: at, pos: fd.pos }; // who has"; assert s.count(a)==1
open(p,'w').write(s.replace(a,"""    B3.S46 = [0, 1, 2].map((i) => {
      if (!off.runners[i]) return null;
      const k = base(i + 1), th = D[fd.pos], cv = cover(D, i + 1, [fd.pos]);
      return [th.xfer, throwTime(dist(at, k), th.arm), cv.t, cv.fd.react, ['P', 'C', '1B', '2B', '3B', 'SS'].indexOf(cv.fd.pos), dist(cv.fd.at, k)];
    });
"""+a))
P
grep -c S46 $2/js/core/ball.js
