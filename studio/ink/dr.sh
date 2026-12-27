#!/bin/bash
# quick drafts: dr.sh FILE NAMES -> contact sheet /tmp sheet
cd "$(dirname "$0")"; export PV=50 SM=4; f=$1; shift
printf '%s\n' "$@" | xargs -P 4 -I{} sh -c "timeout 250 ./bd.sh $f {} | grep -v '^{} draw' | cut -c1-140; python3 grade.py {} 2>&1 | tail -1"
python3 /home/user/tools/sheet.py /tmp/claude-0/s/521923128437/scratchpad/v/n.png $(( $# < 5 ? $# : 5 )) ${H:-760} $(for n in "$@"; do [ -f i2/${n}_g.jpg ] && echo i2/${n}_g.jpg; done)
