#!/bin/bash
set -o pipefail
cd /home/user/Mor
{ python3 -I simplex_identity/time_layer_v2/time_layer_v2.py; echo "exit status: $?"; } > simplex_identity/time_layer_v2/report.txt 2>&1
echo done > /tmp/claude-0/-home-user-Mor/a9b94d11-7cd4-575d-b1ee-1c03b474fcf9/scratchpad/v2.done
