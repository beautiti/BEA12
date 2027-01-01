# Extract every script and output from the transcript
# timestamp: 2026-11-14T11:50:06.121Z
S=/tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad; E=$S/complete_export; rm -rf $E; mkdir -p $E && python3 $S/export_transcript.py /root/.claude/projects/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac.jsonl $E/A_conversation_message_by_message && head -40 $E/A_conversation_message_by_message/00_INDEX.md && ls $E/A_conversation_message_by_message/user_messages | head -3
