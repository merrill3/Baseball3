#!/bin/sh
# A point's table on 104 to 109: every line missed or under 90 % alone, and the chance that all pass.   read.sh ARM [SEEDS]
node tools/lib/audit/rule/rule.js chance tools/lib/audit/r24-04b4/rule.json --quick --trials=4000 --build=$1 --seeds=${2:-104-109} | awk '/two-stage|MISS|OUT|seasons|READY|passes/ {print; next} {if ($(NF)+0 < 90 || $(NF-1)+0<92) print}'
