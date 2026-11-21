#!/bin/bash
echo "container start: $(date -u +%T)" > /tmp/claude-0/-home-user-Mor/a9b94d11-7cd4-575d-b1ee-1c03b474fcf9/scratchpad/repro_container.log
docker run --rm -v /tmp/claude-0/-home-user-Mor/a9b94d11-7cd4-575d-b1ee-1c03b474fcf9/scratchpad/repro:/work simplex-identity >> /tmp/claude-0/-home-user-Mor/a9b94d11-7cd4-575d-b1ee-1c03b474fcf9/scratchpad/repro_container.log 2>&1
echo "container exit status: $?" >> /tmp/claude-0/-home-user-Mor/a9b94d11-7cd4-575d-b1ee-1c03b474fcf9/scratchpad/repro_container.log
echo "container end: $(date -u +%T)" >> /tmp/claude-0/-home-user-Mor/a9b94d11-7cd4-575d-b1ee-1c03b474fcf9/scratchpad/repro_container.log
echo done > /tmp/claude-0/-home-user-Mor/a9b94d11-7cd4-575d-b1ee-1c03b474fcf9/scratchpad/repro.done
