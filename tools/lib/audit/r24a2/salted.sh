#!/bin/bash
# R2.4a, on to the judge (fork2.md section 2): makes a copy's residOf read B3.SALT (a prefix on the id) and B3.ZERO (no own draws), which tweak.js
# sets from the environment. salted.sh COPY_ROOT   (never on the repo itself)
set -e; f="$1/js/core/ratings.js"
sed -i "/function residOf/,/^  }/{s/const id = player.id;/const id = B3.ZERO ? null : player.id;/;s/{ id: String(id) + '|' + type/{ id: (B3.SALT || '') + String(id) + '|' + type/}" "$f"
[ "$(grep -c 'B3.SALT\|B3.ZERO' "$f")" = 2 ]
