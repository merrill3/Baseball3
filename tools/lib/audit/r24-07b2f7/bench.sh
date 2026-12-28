#!/bin/sh
# 7b2f7 (624): a second bench folder beside the first in the scratch copy, the same scripts reading starts M in place of F; and this folder's own scripts and arms put into it. Run again after any change here.   sh bench.sh
A=/root/w/c71/tools/lib/audit; H=$(cd "$(dirname "$0")" && pwd); mkdir -p $A/f7; cp -r $H/../r24-07b2f6/. $A/f7/; cd $A/f7
sed -i -e 's/-F\b/-M/g' man.py unblur.py zero.py known.py cellctl.py gate605.py same.py sec.py ruler.py size.py hand.py
sed -i "s/\['x','v0'\]/['x','v0-M']/" same.py near2.py; cp $H/*.py . ; cp $H/arms/*.json arms/ 2>/dev/null; grep -c -- '-M' man.py unblur.py cellctl.py same.py gate605.py | tr '\n' ' '
