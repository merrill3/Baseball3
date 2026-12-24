#!/bin/sh
# What a round says, in short.   show.sh ARM
O=tools/lib/audit/r24-04b8/trial2/out; grep -E "^(g runs|g HR|g BB%|g BABIP|g whiff|g walk spread|g K% spread|r m|r Disc|r Comm|r t[123] mean|[tm][123]? ?mean|t3 sink|m [012]|k )" $O/$1.txt; grep -E "MISS|lines\." $O/$1.txt; echo "under 97 % at 24 seasons:"; awk '/two-stage, at/{f=1;next} f&&/ (in|OUT) /{for(i=1;i<=NF;i++) if($i=="in"||$i=="OUT") if ($(i+3)+0<97) {print;break}}' $O/$1-chance.txt; grep -E "judge of|good build|NOT READY" $O/$1-chance.txt
