#!/usr/bin/env bash
# SessionStart hook: list PDFs in data/articles/ with no onepagers/<key>.md, and files waiting in incoming/.
cd "$(dirname "$0")/.." || exit 0
missing=()
for f in data/articles/*.pdf; do
  [ -e "$f" ] || continue
  k=$(basename "$f" .pdf)
  [ -f "onepagers/$k.md" ] || missing+=("$k")
done
untagged=$(python3 -I -c "import json,pathlib; t=json.load(open('data/articles/tags.json')) if pathlib.Path('data/articles/tags.json').exists() else {}; print(' '.join(sorted(p.stem for p in pathlib.Path('data/articles').glob('*.pdf') if p.stem not in t)))")
[ -n "$untagged" ] && echo "piezOpen: untagged articles (data/articles/tags.json) — tag per .claude/skills/paper-onepager/tags.md: $untagged"
n_in=$(find incoming -mindepth 1 -maxdepth 1 2>/dev/null | wc -l)
[ "$n_in" -gt 0 ] && echo "piezOpen: $n_in item(s) waiting in incoming/ — run the triage-incoming skill."
[ ${#missing[@]} -gt 0 ] && echo "piezOpen: ${#missing[@]} article(s) without a one-pager — run the paper-onepager skill: ${missing[*]}"
exit 0
