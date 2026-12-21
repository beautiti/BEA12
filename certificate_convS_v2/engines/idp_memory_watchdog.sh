#!/bin/sh
# idp_memory_watchdog.sh - guards the container during the Normaliz IDP run (HilbertBasis on 'polytope' input).
# If that process exceeds LIMIT_KB of resident memory it is stopped (SIGKILL) and the reason is written to
# engines/outputs/normaliz_idp_hilbert_basis.watchdog.txt; the IDP result is then 'not determined'. Polls every 5 s; ends when the run ends.
LIMIT_KB=${LIMIT_KB:-10000000}
OUT=$(dirname "$0")/outputs/normaliz_idp_hilbert_basis.watchdog.txt
while :; do
  PID=$(pgrep -f "normaliz -B -c -f -x=4 normaliz_idp_hilbert_basis" | head -1)
  [ -n "$PID" ] && break
  pgrep -f "engines/run_engines.py" >/dev/null || exit 0
  sleep 5
done
echo "watching pid $PID from $(date -u +%Y-%m-%dT%H:%M:%SZ), limit ${LIMIT_KB} kB resident memory" > "$OUT"
MAX=0
while kill -0 "$PID" 2>/dev/null; do
  RSS=$(awk '/VmRSS/{print $2}' /proc/$PID/status 2>/dev/null); RSS=${RSS:-0}
  [ "$RSS" -gt "$MAX" ] && MAX=$RSS
  if [ "$RSS" -gt "$LIMIT_KB" ]; then
    echo "stopped at $(date -u +%Y-%m-%dT%H:%M:%SZ): resident memory ${RSS} kB > ${LIMIT_KB} kB; IDP not determined" >> "$OUT"; kill -9 "$PID"; exit 0
  fi
  sleep 5
done
# written to a separate file, so that the file hashed by run_engines.py right after the run does not change afterwards
echo "run ended by itself at $(date -u +%Y-%m-%dT%H:%M:%SZ); peak resident memory seen ${MAX} kB" > "$(dirname "$0")/outputs/idp_watchdog_peak_memory.txt"
