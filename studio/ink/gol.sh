#!/bin/bash
# ./go.sh NAMES : drafts, three at a time, each stopped at 110 s
cd "$(dirname "$0")"; export PV=${PV:-55} SM=${SM:-6}
printf '%s\n' "$@" | nice xargs -P 3 -I{} timeout 110 ./bd.sh lampes.py {} | grep -v draw; python3 grade.py "$@"
