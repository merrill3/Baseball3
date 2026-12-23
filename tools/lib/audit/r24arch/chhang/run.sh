cd /tmp/claude-0/s/436410762147/scratchpad/hang/H
one(){ w=$1; s=$2; SALT=$s- LEVERS="{\"scType\":{\"CH\":$w}}" node tools/lib/audit/r24a2/season.js /tmp/claude-0/s/436410762147/scratchpad/hang/H $s /tmp/claude-0/s/436410762147/scratchpad/hang/out/w$w-$s.json > /tmp/claude-0/s/436410762147/scratchpad/hang/out/w$w-$s.log 2>&1; }
export -f one
for s in 104 105 106 107 108 109; do for w in 1 0.5 0; do echo $w $s; done; done | xargs -P 3 -L1 bash -c 'one $0 $1'
