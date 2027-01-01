#!/bin/sh
# idp_live_status.sh - writes IDP_LIVE_STATUS.txt from the raw output of system commands only (no interpretation),
# so that the state of the running IDP step can be checked on GitHub. Read-only towards the run; changes nothing else.
cd "$(dirname "$0")"
F=engines/outputs/normaliz_idp_hilbert_basis.stdout.txt
{
  echo "date -u:"; date -u
  echo; echo "uptime:"; uptime
  echo; echo "ps -o pid,etime,time,rss,args (normaliz / run_idp.py / continue script):"
  ps -eo pid,etime,time,rss,args | grep -E "normaliz -B|run_idp.py|continue_after_container_restart" | grep -v grep || echo "(no such process)"
  echo; echo "Normaliz output file $F:"
  ls -la --time-style=full-iso "$F"
  sha256sum "$F"
  echo; echo "number of '|' on the last line of the file:"; tail -n 1 "$F" | tr -cd '|' | wc -c
  echo; echo "last 8 lines of the file:"; tail -n 8 "$F"
  echo; echo "last 3 lines of pipeline_log.txt:"; tail -n 3 pipeline_log.txt
} > IDP_LIVE_STATUS.txt 2>&1
