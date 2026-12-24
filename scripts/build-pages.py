#!/usr/bin/env python3
"""Stage the static site: a home page and the 36 platforms.

  python3 scripts/build-pages.py <output-folder>

Only the files named here are copied. Student folders are never published.
All links are relative, so the site works under /<repo-name>/.
"""
import html
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLATFORM_FILES = ("index.html", "platform.gif", "platform.tr.gif", "logo.png", "cover.png")
TASK_FILES = ("index.html", "gorev.gif", "gorev.tr.gif")


def name_of(platform: Path) -> str:
    return re.search(r"<h1>(.*?)</h1>", (platform / "index.html").read_text(encoding="utf-8")).group(1)


def add_links(page: Path, links: str) -> None:
    text = page.read_text(encoding="utf-8")
    assert "</main>" in text, page
    page.write_text(text.replace("</main>", links + "</main>"), encoding="utf-8")


def both(href: str, en: str, tr: str) -> str:
    return f'<p><a class="en" href="{href}">{en}</a><a class="tr" href="{href}" hidden>{tr}</a></p>\n'


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    out = Path(sys.argv[1]).resolve()
    if out == ROOT or out in ROOT.parents or (out.exists() and any(out.iterdir())):
        print("output folder must be empty or new:", out)
        return 1
    out.mkdir(parents=True, exist_ok=True)

    cards = []
    for platform in sorted(p for p in (ROOT / "platforms").iterdir() if p.is_dir()):
        dest = out / "platforms" / platform.name
        dest.mkdir(parents=True)
        for file in PLATFORM_FILES:
            shutil.copy(platform / file, dest / file)
        links = ""
        for task in sorted(t for t in (platform / "tasks").iterdir() if t.is_dir()):
            (dest / "tasks" / task.name).mkdir(parents=True)
            for file in TASK_FILES:
                shutil.copy(task / file, dest / "tasks" / task.name / file)
            links += both(f"tasks/{task.name}/", "Open the task", "Görevi aç")
            add_links(dest / "tasks" / task.name / "index.html", both("../../", "Back to the platform", "Platforma dön"))
        add_links(dest / "index.html", links + both("../../", "All platforms", "Tüm platformlar"))
        name = html.escape(name_of(platform))
        cards.append(f'<a class="card" href="platforms/{platform.name}/"><img src="platforms/{platform.name}/logo.png" alt="" loading="lazy"><span>{name}</span></a>')

    # Same style and EN | TR switch as the platform pages.
    sample = (ROOT / "platforms" / "pazar-sepeti" / "index.html").read_text(encoding="utf-8")
    style = re.search(r"<style>(.*?)</style>", sample, re.S).group(1)
    script = re.search(r"<script>.*?</script>", sample, re.S).group(0)
    (out / "index.html").write_text(f"""<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>platforms-lab</title>
<style>{style}
.grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(130px, 1fr)); gap: 10px; }}
.card {{ display: block; text-align: center; text-decoration: none; color: inherit; background: #ffffff; border: 2px solid #1f4e79; padding: 8px; }}
.card img {{ border: 0; width: 100%; }}
</style>
<main>
<nav>
<button type="button" data-set="en" aria-pressed="true">EN</button>
<button type="button" data-set="tr" aria-pressed="false">TR</button>
</nav>
<h1>platforms-lab</h1>
<p class="en">One Ubuntu server, thirty-six platforms. Open Source Operating Systems (MYO203).</p>
<p class="tr" hidden>Tek Ubuntu sunucusu, otuz altı platform. Açık Kaynak İşletim Sistemleri (MYO203).</p>
<div class="grid">
{chr(10).join(cards)}
</div>
<p><a href="LICENSE">Apache License 2.0</a></p>
</main>
{script}
""", encoding="utf-8")
    shutil.copy(ROOT / "LICENSE", out / "LICENSE")
    (out / ".nojekyll").touch()
    print(f"staged {len(cards)} platforms in {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
