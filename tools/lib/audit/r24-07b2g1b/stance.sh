#!/bin/sh
# Savant's batting-stance page, one file a season (hitters.py reads them; never committed)
D=${1:-/root/w/st}; mkdir -p $D
for y in 2024 2025 2026; do curl -s -m 60 --compressed -A Mozilla/5.0 -o $D/stance$y.csv "https://baseballsavant.mlb.com/visuals/batting-stance?csv=true&seasonStart=$y&seasonEnd=$y&minSwings=1"; done
