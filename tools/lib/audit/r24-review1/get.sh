#!/bin/sh
# Baseball-Reference's season pages, 3 seconds apart as its robots.txt asks; they stay out of git.   sh get.sh DIR
mkdir -p $1; cd $1; for y in 2021 2022 2023 2024 2025 2026; do for k in standard-batting standard-pitching standings schedule; do f=$y-$k.shtml; [ -s $f ] || { curl -s -A Mozilla/5.0 -m 60 -o $f https://www.baseball-reference.com/leagues/majors/$f; sleep 3.2; }; done; done
