#!/bin/bash
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
python3 - "$root" <<'PY'
import json, sys
from pathlib import Path
root = Path(sys.argv[1])
prot = json.loads((root / "branch-protection.json").read_text())
assert prot["required_pull_request"] is True
assert prot["block_direct_push_master"] is True
assert prot["block_force_push"] is True
assert prot["required_status_checks"] == ["ci"]
topics = sorted(p for p in (root / "platforms").iterdir() if p.is_dir())
assert len(topics) >= 36, len(topics)
for topic in topics:
    page = (topic / "index.html").read_text()
    assert 'lang="en"' in page and 'class="tr"' in page
    assert 'src="platform.gif"' in page and 'platform.tr.gif' in page
    assert (topic / "platform.gif").stat().st_size > 1000
    assert (topic / "platform.tr.gif").stat().st_size > 1000
    tasks = sorted(p for p in (topic / "tasks").iterdir() if p.is_dir())
    assert len(tasks) == 1, topic.name
    for task in tasks:
        html = (task / "index.html").read_text()
        assert 'src="gorev.gif"' in html and 'gorev.tr.gif' in html
        assert (task / "gorev.gif").stat().st_size > 1000
        assert (task / "gorev.tr.gif").stat().st_size > 1000
print(f"ok {len(topics)} platforms")
PY
# In a pull request (BASE_SHA set) only the files it changes are checked, so one
# broken file already on master cannot block everyone else.
if [ -n "${BASE_SHA:-}" ]; then
  changed=$(git -C "$root" -c core.quotepath=off diff --name-only --no-renames "$BASE_SHA"...HEAD)
  mine=$(printf '%s\n' "$changed" | grep -E '^platforms/[^/]+/students/' || true)
  other=$(printf '%s\n' "$changed" | grep -vE '^platforms/[^/]+/students/' || true)
  if [ -n "$mine" ]; then
    [ -z "$other" ] || { echo "a student pull request may change only students/ folders:"; echo "$other"; exit 1; }
    [ "$(printf '%s\n' "$mine" | cut -d/ -f4 | sort -u | wc -l)" -eq 1 ] || { echo "one student number per pull request"; exit 1; }
  fi
  files=$(printf '%s\n' "$mine" | grep '/apply\.sh$' || true)
else
  files=$(cd "$root" && ls platforms/*/students/*/apply.sh 2>/dev/null || true)
fi
for f in $files; do
  [ ! -f "$root/$f" ] || bash -n "$root/$f"
done
