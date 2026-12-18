# makes tweaks/NAME.js setting B3.tune keys: sh mk.sh NAME BALL.key=val [BALL.key=val ...]
n=$1; shift; f=$(dirname $0)/$n.js; echo "'use strict';
// R2.3n1 measuring point (B3_TWEAK): $*
module.exports = (B3) => {" > $f
for kv in "$@"; do k=${kv%%=*}; v=${kv#*=}; echo "  B3.tune.${k} = ${v};" >> $f; done; echo "};" >> $f
