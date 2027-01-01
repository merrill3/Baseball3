#!/bin/sh
# 4d1 (739): catchers' targets, 2024 to 2026: Open Command (Tom Kim, open-command.com, CC BY-NC-SA 4.0), to measure only, into /root/w/oc, never committed. Run after fetch.sh: one request at a time.   sh oc.sh
mkdir -p /root/w/oc; cd /root/w/oc; for y in 2024 2025 2026; do for f in targets pbp_info; do [ -s $f-$y.csv.gz ] && continue
c=$(curl -sL -m 280 -o t.gz -w '%{http_code}' "https://huggingface.co/datasets/tomdoyo/open-command/resolve/main/$y/$f.csv.gz"); [ "$c" = 200 ] && gzip -t t.gz && mv t.gz $f-$y.csv.gz || { rm -f t.gz; echo "stopped: $f $y code $c"; exit 1; }; sleep 1; done; done; echo "targets $(ls *.csv.gz | wc -l)"
