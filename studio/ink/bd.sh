#!/bin/bash
# ./bd.sh file.py scene ...   draws the scene, then inks it
cd "$(dirname "$0")"; export INK=1 TH=2 PV=${PV:-100} SM=${SM:-8}; f=$1; shift; b=$(date +%s)
o=$(timeout 1500 python3 $f "$@" 2>&1 | grep -E "^OK|Error|BAD"); echo "$* | $o" | cut -c1-110
for n in $(echo "$o" | sed -n 's/^OK \([a-zA-Z0-9_]*\).*/\1/p'); do m=$(date +%s); nice python3 inkbd.py $n 2>&1 | tail -2; echo "$n draw $((m-b))s ink $(( $(date +%s)-m ))s"; done
