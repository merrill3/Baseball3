#!/bin/bash
# drafts, two at a time:  draft.sh OUTDIR SPP view-time view-time ...   (extra options in OPT)
O=$1; P=$2; shift 2; printf '%s\n' "$@" | xargs -P 2 -I{} bash -c 'v={}; "$0"/run.sh "'$O'" "${v%-*}" "${v#*-}" --spp='$P' --threads=2 '"$OPT"' 2>&1 | grep -v Deprec | grep "rror\|render\|line" | sed "s/^/{} /"' "$(dirname "$0")"
