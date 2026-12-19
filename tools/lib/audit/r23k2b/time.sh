#!/bin/bash
# R2.3k2b: the season's time on seed 1, alone (nothing else running). Usage: time.sh OUTDIR NAME
H=$(cd "$(dirname "$0")" && pwd); O=$2; N=$2; cd "$H/../../../.."; mkdir -p $1
node tools/seasontest.js --seed=1 --json=$1/$2-time.season.json > $1/$2-time.season.txt 2>&1; grep -o '"league.seconds": [0-9.]*' $1/$2-time.season.json
