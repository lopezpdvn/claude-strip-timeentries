#!/usr/bin/env python3
import json, os, re, sys, tempfile

data = json.load(sys.stdin)
inp = data.get('tool_input', {})
p = inp.get('file_path', '')

if not p.endswith('.md') or not os.path.exists(p):
    sys.exit(0)

with open(p, encoding='utf-8') as f:
    content = f.read()

if not re.search(r'^timeEntries:', content, re.MULTILINE):
    sys.exit(0)

stripped = re.sub(r'(?m)^timeEntries:\r?\n(?:[ \t]+[^\r\n]*\r?\n)*', '', content)

tmp = os.path.join(tempfile.gettempdir(), 'ccstrip_' + os.path.basename(p))
with open(tmp, 'w', encoding='utf-8') as f:
    f.write(stripped)

ui = {'file_path': tmp}
if inp.get('limit') is not None:
    ui['limit'] = inp['limit']
if inp.get('offset') is not None:
    ui['offset'] = inp['offset']

print(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'updatedInput': ui}}))
