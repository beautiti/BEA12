# Inspect scratch folders and transcript structure
# timestamp: 2026-11-14T11:49:33.856Z
cd /tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad && ls -la work prof rt; ls /root/.claude/projects/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/ | head; python3 -c "
import json
n=0;types={}
for line in open('/root/.claude/projects/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac.jsonl'):
  o=json.loads(line); t=o.get('type'); types[t]=types.get(t,0)+1
print(types)"
