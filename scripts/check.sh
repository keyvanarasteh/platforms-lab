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
if compgen -G "$root/platforms/*/students/*/apply.sh" > /dev/null; then
  for f in "$root"/platforms/*/students/*/apply.sh; do
    bash -n "$f"
  done
fi
