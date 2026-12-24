#!/bin/sh
# What a round says, in short.   show.sh ARM
O=tools/lib/audit/r24-04b8/trial4/out; grep -E "^(g runs|g HR|g BB%|g BABIP|g whiff|g walk spread|g K% spread|r m|r Disc|r Comm|r t[123] mean|[tm][123]? ?mean|t3 sink|m [012]|k |v )" $O/$1.txt | sed 's/ (read only)//'; echo; grep -E "MISS|lines\." $O/$1.txt; echo "under 99 % at 24 seasons:"; sed -n 's/^\(.*\]\)  \(in \|OUT\)  *[0-9.]*  *[0-9.]*  *\([0-9.]*\).*$/\3 | \1/p' $O/$1-chance.txt | awk '$1<99' | sort -n; grep -E "judge of|good build|NOT READY" $O/$1-chance.txt
