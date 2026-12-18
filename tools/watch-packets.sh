#!/bin/bash
# Zero-token watcher: every 15 min, list each claude/r23* branch's state.md report sections (## 2xx.) that the Phase 2 branch
# doesn't have; exit (waking the architect) only when such a section appears that wasn't there at the start (a packet finished).
cd /home/user/Baseball3
BASE=${BASE:-claude/optimistic-rubin-5osy34}  # the Phase 2 head this session merges into
heads() { grep -o '^## [0-9][0-9]*\.' | sort -u; }
snap() {
  git fetch -q origin "$BASE" 2>/dev/null
  main=$(git show "origin/$BASE:state.md" 2>/dev/null | heads)
  for b in $(git ls-remote origin 'refs/heads/claude/r23*' 2>/dev/null | awk '{print $2}' | sed 's|refs/heads/||'); do
    git fetch -q origin "$b" 2>/dev/null || continue
    comm -13 <(echo "$main") <(git show "origin/$b:state.md" 2>/dev/null | heads) | sed "s|^|$b |"
  done | sort -u
}
base=$(snap)
while true; do
  sleep 900
  now=$(snap)
  new=$(comm -13 <(echo "$base") <(echo "$now"))
  if [ -n "$new" ]; then echo "NEW REPORT $(date -u +%H:%M)"; echo "$new"; exit 0; fi
done
