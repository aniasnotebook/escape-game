#!/bin/bash
# ./draw.sh preview "stills.py m7" "rooms.py salon"     quick and small, about 25 seconds each
# ./draw.sh full "stills.py m7"                         1 to 3 minutes each, two at a time
# Pictures land in i/, positions of the numbers in r/, raw layers in x/.
cd "$(dirname "$0")"; mkdir -p i r x; mode=$1; shift
export INK=1 TH=2 PV=125 SM=8; [ "$mode" = preview ] && export PV=60 SM=6
one(){ o=$(timeout 900 python3 $1 2>&1 | grep -E "^OK|Error" | cut -c1-120); echo "$1: ${o:-nothing drawn}"; for n in $(echo "$o" | sed -n 's/^OK \([a-zA-Z0-9_]*\).*/\1/p'); do python3 ink.py $n; done; }
export -f one; printf '%s\n' "$@" | nice xargs -d '\n' -P 2 -I{} bash -c 'one "{}"'
