#!/bin/bash
# every train picture at full size, three at a time
cd "$(dirname "$0")"; export PV=100 SM=8
printf '%s\n' "$@" | nice xargs -P 3 -I{} timeout 220 ./bd.sh lampes.py {} | grep -v draw; python3 grade.py "$@"; echo ALL DONE
