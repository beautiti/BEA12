#!/usr/bin/env python3
"""Walk the full conversation transcript message by message and export every script and every machine output:
- every file written (each version), every edit, every shell command (scripts run inline) with its output,
- every other tool call with its input and result, and every user message, in chronological order.
Usage: python3 export_transcript.py <transcript.jsonl> <out_dir>"""
import sys, os, json, re
src, out = sys.argv[1], sys.argv[2]
for sub in ("user_messages", "files_written", "edits", "shell_commands", "other_tools"): os.makedirs(os.path.join(out, sub), exist_ok=True)
def safe(p): return re.sub(r"[^A-Za-z0-9._-]+", "_", p.strip("/"))[-150:]
def text_of(c):
    if isinstance(c, str): return c
    if isinstance(c, list):
        parts = []
        for b in c:
            if isinstance(b, dict):
                if b.get("type") == "text": parts.append(b.get("text", ""))
                elif b.get("type") == "tool_result": parts.append(text_of(b.get("content")))
                elif b.get("type") == "image": parts.append("[image]")
            else: parts.append(str(b))
        return "\n".join(parts)
    return json.dumps(c, ensure_ascii=False)
calls = {}; order = []; idx = []; seq = 0; umsg = 0
entries = [json.loads(l) for l in open(src)]
for e in entries:
    t = e.get("type"); msg = e.get("message") or {}; ts = e.get("timestamp", "")
    content = msg.get("content")
    if t == "user":
        if isinstance(content, list) and any(isinstance(b, dict) and b.get("type") == "tool_result" for b in content):
            for b in content:
                if isinstance(b, dict) and b.get("type") == "tool_result" and b.get("tool_use_id") in calls:
                    calls[b["tool_use_id"]]["result"] = text_of(b.get("content"))
        else:
            txt = text_of(content)
            if not txt.strip(): continue
            umsg += 1; open(os.path.join(out, "user_messages", f"{umsg:04d}.txt"), "w").write(f"timestamp: {ts}\n\n{txt}")
            idx.append(("U", umsg, ts, txt))
    elif t == "assistant" and isinstance(content, list):
        for b in content:
            if isinstance(b, dict) and b.get("type") == "tool_use":
                seq += 1; c = dict(seq=seq, ts=ts, name=b.get("name"), input=b.get("input", {}), result=None, after_user=umsg)
                calls[b.get("id")] = c; order.append(c); idx.append(("T", seq, ts, c))
lines = ["# Chronological index of the whole conversation", "", "U = user message (full text in user_messages/), T = tool call (script / command / output)", ""]
nfiles = nedits = nsh = noth = 0
for kind, num, ts, obj in idx:
    if kind == "U":
        first = obj.strip().replace("\n", " ")[:200]; lines.append(f"\n## U{num:04d}  {ts}\n{first}\n"); continue
    c = obj; nm = c["name"]; inp = c["input"]; res = c["result"] if c["result"] is not None else "[no result recorded]"
    if nm == "Write":
        p = inp.get("file_path", ""); fn = f"{c['seq']:05d}__{safe(p)}"
        open(os.path.join(out, "files_written", fn), "w").write(inp.get("content", ""))
        lines.append(f"- T{c['seq']:05d} Write `{p}` -> files_written/{fn}"); nfiles += 1
    elif nm == "Edit":
        p = inp.get("file_path", ""); fn = f"{c['seq']:05d}__{safe(p)}.edit.txt"
        open(os.path.join(out, "edits", fn), "w").write(f"file: {p}\nreplace_all: {inp.get('replace_all', False)}\n\n----- OLD -----\n{inp.get('old_string','')}\n\n----- NEW -----\n{inp.get('new_string','')}\n\n----- RESULT -----\n{res}\n")
        lines.append(f"- T{c['seq']:05d} Edit `{p}` -> edits/{fn}"); nedits += 1
    elif nm == "Bash":
        fn = f"{c['seq']:05d}"
        open(os.path.join(out, "shell_commands", fn + ".sh"), "w").write(f"# {inp.get('description','')}\n# timestamp: {c['ts']}\n{inp.get('command','')}\n")
        open(os.path.join(out, "shell_commands", fn + ".output.txt"), "w").write(res)
        lines.append(f"- T{c['seq']:05d} Bash: {inp.get('description','')} -> shell_commands/{fn}.sh + .output.txt"); nsh += 1
    else:
        fn = f"{c['seq']:05d}__{safe(nm)}.json"
        json.dump(dict(tool=nm, timestamp=c["ts"], input=inp, result=res), open(os.path.join(out, "other_tools", fn), "w"), ensure_ascii=False, indent=1)
        lines.append(f"- T{c['seq']:05d} {nm} -> other_tools/{fn}"); noth += 1
open(os.path.join(out, "00_INDEX.md"), "w").write("\n".join(lines) + "\n")
print(f"user messages {umsg}, tool calls {seq}: files written {nfiles}, edits {nedits}, shell commands {nsh}, other {noth}")
