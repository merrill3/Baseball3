#!/bin/sh
# Item 4, all of it, 4 at a time.   sh breakit.sh OUT_DIR GAMES     from the repo's root
O=$1; mkdir -p $O; I=tools/lib/audit/r24-review1/item4.js; node $I list | awk '{print NR "\t" $0}' | xargs -d '\n' -P 4 -I{} sh -c 'n=$(printf "%s" "$1" | cut -f1); c=$(printf "%s" "$1" | cut -f2); [ -s '$O'/$n.json ] || node '$I' "$c" '$2' '$O'/$n.json' x {}
for s in 501 502 503; do for t in "none" "starter out after two innings" "steal every chance"; do printf '%s\t%s\n' "$s" "$t"; done; done | xargs -d '\n' -P 4 -I{} sh -c 's=$(printf "%s" "$1" | cut -f1); t=$(printf "%s" "$1" | cut -f2); f="'$O'/season-$s-$t.json"; [ -s "$f" ] || node '$I' season $s "$t" "$f"' x {}
