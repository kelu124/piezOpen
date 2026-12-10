#!/usr/bin/env python3
"""Claude Code PostToolUse hook (Write|Edit|Bash).

When a tool call touches data/articles/, onepagers/, incoming/ or tags.json:
  - if tags.json changed: re-run scripts/build_tags.py (regenerates TAGS.md);
  - if any article PDF lacks a one-pager or a tags.json entry: inject a reminder into Claude's context.
Silent otherwise. Never blocks.
"""
import json, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
try:
    ev = json.load(sys.stdin)
except Exception:
    sys.exit(0)
ti = ev.get("tool_input") or {}
blob = " ".join(str(ti.get(k, "")) for k in ("file_path", "command", "path"))
if not any(s in blob for s in ("data/articles", "onepagers", "incoming", "tags.json", "tags_vocab.json")):
    sys.exit(0)

msgs = []
if "tags" in blob:
    r = subprocess.run([sys.executable, str(ROOT / "scripts/build_tags.py")], capture_output=True, text=True, cwd=ROOT)
    errs = [l for l in r.stdout.splitlines() if l.startswith("ERROR")]
    if errs:
        msgs.append("tags.json does not validate (TAGS.md not regenerated):\n" + "\n".join(errs[:15]))
pdfs = {p.stem for p in (ROOT / "data/articles").glob("*.pdf")}
try:
    tagged = set(json.loads((ROOT / "data/articles/tags.json").read_text()))
except Exception:
    tagged = set()
no_op = sorted(k for k in pdfs if not (ROOT / "onepagers" / f"{k}.md").exists())
no_tag = sorted(pdfs - tagged)
if no_op:
    msgs.append(f"Articles without a one-pager ({len(no_op)}): {' '.join(no_op)} — run the paper-onepager skill.")
if no_tag:
    msgs.append(f"Articles not tagged in data/articles/tags.json ({len(no_tag)}): {' '.join(no_tag)} — "
                "tag them per .claude/skills/paper-onepager/tags.md, then python3 scripts/build_tags.py.")
if msgs:
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": "piezOpen: " + "\n".join(msgs)}}))
sys.exit(0)
