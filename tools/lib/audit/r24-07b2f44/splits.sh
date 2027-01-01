#!/bin/sh
# 7b2f44 (713): Savant's running splits, 2025, one request, curl's own User-Agent; the file stays outside the repository.   sh splits.sh
mkdir -p /root/w/g44; curl -sL -m 90 -o /root/w/g44/splits.csv -w '%{http_code} %{size_download}\n' 'https://baseballsavant.mlb.com/running_splits?type=raw&bats=&year=2025&position=&team=&min=5&csv=true'; head -1 /root/w/g44/splits.csv | cut -c1-600
