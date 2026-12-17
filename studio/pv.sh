#!/bin/bash
# usage: pv.sh ep sheet.png "0.15 0.6 0.9" [shot numbers...]; previews every shot at real length at several fractions
EP=$1; OUT=$2; FR=$3; shift 3
python3 plan.py $EP ../voices/$EP.wav $EP ${EP}_plan.json
python3 - $EP "$FR" "$@" <<'P' | xargs -P 2 -L 1 bash -c 'python3 pvone.py '$EP' $0 $1 "${@:2}" 2>&1 | grep -v EGL | grep -E "Error|error|line|PV" '
import json, sys
p = json.load(open(sys.argv[1] + "_plan.json"))
ks = [int(x) for x in sys.argv[3:]] or range(len(p["shots"]))
for k in ks: print(k, p["shots"][k]["n"], sys.argv[2])
P
python3 pvsheet.py $EP $OUT "$@"
