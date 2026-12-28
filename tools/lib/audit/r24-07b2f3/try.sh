#!/bin/sh
# 7b2f3 (559): tries on seeds 104 to 107, in /root/w/r8, in the scratch copy /root/w/copy59 (r24-07b2r2/copy50.sh, then scratch.py).   sh try.sh ARM ..
cd "$(dirname "$0")"; export COPY=/root/w/copy59; for a in "$@"; do sh ../r24-07b2r2/play50.sh /root/w/r8 $a arms/$a.json ${S-104 105 106 107}; done
