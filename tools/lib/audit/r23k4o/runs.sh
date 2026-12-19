#!/bin/bash
# R2.3k4o: the tables' runs, seeds 31-36 (READ ONLY), head / build / buildfix. Usage: runs.sh WT OUTDIR
H=$(cd "$(dirname "$0")" && pwd); WT=$1; O=$2
BUILD="set=1,relc=1.35,cf=1,za=1.7,zb=3,m0=1.33,me=1.16,ma=0.79,mb=1.21,ss=1"
for s in 31 32 33 34 35 36; do echo "$H/one.sh $WT $O head $s '' ''"; echo "$H/one.sh $WT $O build $s '$BUILD' ''"; echo "$H/one.sh $WT $O buildfix $s '$BUILD' 'fix=1'"; done | xargs -P4 -I{} bash -c "{}"
