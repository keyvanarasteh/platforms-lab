#!/usr/bin/env python3
"""Stage the static site: an app-style home page and the 36 platforms.

Each platform opens as a window on the home page. The window shows the platform
and task pages themselves, next to short notes on what to hand in (no solutions).

  python3 scripts/build-pages.py <output-folder>

Only the files named here are copied. Student folders are never published.
All links are relative, so the site works under /<repo-name>/.
"""
import html
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "scripts" / "site"
REPO = "https://github.com/keyvanarasteh/platforms-lab"
REQUIRED = ("pazar-sepeti", "kapiya-tabak", "serit-cagir")
HARD = ("gece-nobet", "saat-kulesi", "uc-kapi", "yesil-kilit", "uzak-masa")
SERVICE_TASKS = ("acilis-servisi", "ag-bekle")
PLATFORM_FILES = ("index.html", "platform.gif", "platform.tr.gif", "logo.png", "cover.png")
TASK_FILES = ("index.html", "gorev.gif", "gorev.tr.gif")


def name_of(platform: Path) -> str:
    return re.search(r"<h1>(.*?)</h1>", (platform / "index.html").read_text(encoding="utf-8")).group(1)


def add_links(page: Path, links: str) -> None:
    """Add the site links and the window mode to a staged copy of a page."""
    text = page.read_text(encoding="utf-8")
    assert "</main>" in text, page
    window = (SITE / "window.html").read_text(encoding="utf-8")
    text = text.replace("</main>", f'<div class="site-link">{links}</div></main>')
    page.write_text(text + window, encoding="utf-8")


def both(href: str, en: str, tr: str) -> str:
    return f'<p><a class="en" href="{href}">{en}</a><a class="tr" href="{href}" hidden>{tr}</a></p>\n'


def t(en: str, tr: str, tag: str = "span") -> str:
    return f'<{tag} class="en">{en}</{tag}><{tag} class="tr" hidden>{tr}</{tag}>'


def rows(*items: tuple[str, str]) -> str:
    return '<div class="card">' + "".join(f"<div>{t(en, tr)}</div>" for en, tr in items) + "</div>"


def panes(slug: str, task: str) -> list[tuple]:
    """(key, English title, Turkish title, colour, glyph, body, shows a page)."""
    base = f"platforms/{slug}"
    mine = f"platforms/{slug}/students/&lt;student-no&gt;/"

    def frame(path: str, title: str) -> str:
        return f'<iframe title="{title}" data-src="{path}"></iframe>'

    out = [
        ("about", "About", "Hakkında", "#8e8e93", "i", frame(f"{base}/index.html", "Platform"), True),
        ("task", "Task", "Görev", "#2f66f6", "✓", frame(f"{base}/tasks/{task}/index.html", "Task"), True),
    ]
    if slug in REQUIRED:
        out.append(("predict", "Door prediction", "Kapı tahmini", "#af52de", "?", rows(
            ("Do this before you write <code>apply.sh</code>.", "Bunu <code>apply.sh</code> yazmadan önce yap."),
            (f"From the repository root run <code>python3 scripts/predict.py {slug} &lt;student-no&gt;</code>.", f"Depo kökünde <code>python3 scripts/predict.py {slug} &lt;numara&gt;</code> çalıştır."),
            ("Answer the nine lines in <code>predict.txt</code>, then run it again to draw <code>predict.svg</code>.", "Dokuz satırı <code>predict.txt</code> içinde cevapla, sonra tekrar çalıştır: <code>predict.svg</code> çizilir."),
        ), False))
    out.append(("rooms", "Rooms", "Odalar", "#34a853", "⌂", rows(
        (f"Write <code>apply.sh</code> in <code>{mine}</code>.", f"<code>{mine}</code> içinde <code>apply.sh</code> yaz."),
        (f"<code>app/</code> belongs to <code>{slug}-dev</code>, mode 770.", f"<code>app/</code> <code>{slug}-dev</code> grubunundur, mod 770."),
        (f"<code>log/</code> belongs to <code>{slug}-sec</code>, mode 750.", f"<code>log/</code> <code>{slug}-sec</code> grubunundur, mod 750."),
        (f"<code>data/</code> belongs to <code>{slug}-db</code>, mode 770.", f"<code>data/</code> <code>{slug}-db</code> grubunundur, mod 770."),
        (f'One command per line. Read the <a href="{REPO}/blob/master/permissions-SKILL.md" target="_blank" rel="noopener">permissions page</a>.', f'Her satırda bir komut. <a href="{REPO}/blob/master/permissions-SKILL.md" target="_blank" rel="noopener">İzin sayfasını</a> oku.'),
    ), False))
    if task in SERVICE_TASKS:
        out.append(("program", "Program", "Program", "#ff9500", "{}", rows(
            (f"Write <code>{slug}.py</code>.", f"<code>{slug}.py</code> yaz."),
            ("It prints <code>ayakta &lt;student-no&gt;</code>, with your number in the file.", "<code>ayakta &lt;numara&gt;</code> yazdırır; numaran dosyanın içinde geçer."),
        ), False))
        unit = [
            (f"Write <code>{slug}.service</code>.", f"<code>{slug}.service</code> yaz."),
            ("<code>ExecStart</code> runs your program.", "<code>ExecStart</code> programını çalıştırır."),
            ("It is wanted by <code>multi-user.target</code>, so it starts at boot.", "<code>multi-user.target</code> ister; açılışta başlar."),
        ]
        if task == "ag-bekle":
            unit.append(("It comes after <code>network-online.target</code> and also wants it.", "<code>network-online.target</code> sonrasında başlar ve onu ister."))
        out.append(("service", "Service", "Servis", "#ff6b35", "⚙", rows(*unit), False))
    else:
        out.append(("commands", "Commands", "Komutlar", "#ff9500", "›_", rows(
            ("Write <code>task.sh</code>: the commands on the Task page, in that order, one per line.", "<code>task.sh</code> yaz: Görev sayfasındaki komutlar, aynı sırayla, her satırda bir tane."),
            ("Run them one at a time on your own server.", "Kendi sunucunda tek tek çalıştır."),
        ), False))
    capture = ('<pre>export SYSTEMD_PAGER=cat\nscript output.txt</pre>')
    out.append(("output", "Output", "Çıktı", "#00a3bf", "≡",
        rows(("Start recording.", "Kaydı başlat.")) + capture
        + rows(("Run the commands on the Task page, then type <code>exit</code> twice: the first leaves SSH, the second stops the recording.", "Görev sayfasındaki komutları çalıştır, sonra iki kez <code>exit</code> yaz: ilki SSH oturumunu, ikincisi kaydı kapatır.") if task == "remote-ssh" else
               ("Run the commands on the Task page, then type <code>exit</code>.", "Görev sayfasındaki komutları çalıştır, sonra <code>exit</code> yaz."),
               ("It must be your own server. Identical outputs are marked as copies.", "Kendi sunucun olmalı. Aynı çıktılar kopya işaretlenir.")), False))
    out.append(("submit", "Hand in", "Teslim", "#ff3b30", "↑",
        rows((f"At least one commit starts with <code>{slug}:</code> and touches no other platform’s student folder.", f"En az bir commit <code>{slug}:</code> ile başlar ve başka platformun öğrenci klasörüne dokunmaz."),
             ("Open the pull request against <code>master</code> of your own fork.", "Pull request’i kendi fork’unun <code>master</code> dalına aç.")), False))
    return out


def watch(chapter: str) -> str:
    """A link from a platform window to the matching guide video."""
    return f'<button type="button" class="watch" data-guide="{chapter}">▶ {t("Watch how", "Videoda izle")}</button>'


def guide_panes() -> list[tuple]:
    out = []
    for n, c in enumerate(json.loads((SITE / "guide.json").read_text(encoding="utf-8")), 1):
        video = c["youtube"]
        assert re.fullmatch(r"(|[A-Za-z0-9_-]{11})", video), f"guide.json: youtube must be the 11-character id, not {video!r}"
        if video:
            player = (f'<iframe class="video" title="{c["en"]}" data-video="https://www.youtube-nocookie.com/embed/{video}" '
                      'allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>')
        else:
            player = f'<div class="video soon">{t("Video coming soon", "Video yakında")}</div>'
        out.append((c["id"], c["en"], c["tr"], "#2f66f6", str(n), player + rows(*c["steps"]), False))
    return out


def window(slug: str, name: str, task: str) -> str:
    chapters = {"predict": "predict", "rooms": "rooms", "output": "output", "submit": "hand-in"}
    mine = [p[:5] + (p[5] + (watch(chapters[p[0]]) if p[0] in chapters else ""),) + p[6:] for p in panes(slug, task)]
    return dialog(slug, name, mine)


def dialog(wid: str, name: str, items: list[tuple]) -> str:
    side, heads, body = "", "", ""
    for n, (key, en, tr, colour, glyph, content, is_page) in enumerate(items):
        on, hidden = (' class="on"', "") if n == 0 else ("", " hidden")
        side += f'<button type="button" data-pane="{key}"{on}><i style="background:{colour}">{glyph}</i>{t(en, tr)}</button>'
        heads += f'<span data-pane="{key}"{'' if n == 0 else ' style="display:none"'}>{t(en, tr)}</span>'
        body += f'<section data-pane="{key}"{' class="page"' if is_page else ''}{hidden}>{content}</section>'
    return (f'<dialog id="{wid}" aria-label="{name}"><aside><div class="lights"><form method="dialog"><button aria-label="Close"></button></form><i></i><i></i></div>{side}</aside>'
            f"<article><h2>{heads}</h2>{body}</article></dialog>\n")


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    out = Path(sys.argv[1]).resolve()
    if out == ROOT or out in ROOT.parents or (out.exists() and any(out.iterdir())):
        print("output folder must be empty or new:", out)
        return 1
    out.mkdir(parents=True, exist_ok=True)

    icons, windows = {}, ""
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
        slug, name = platform.name, html.escape(name_of(platform))
        task = next(t.name for t in (platform / "tasks").iterdir() if t.is_dir())
        icons[slug] = f'<button type="button" class="app" data-open="{slug}"><img src="platforms/{slug}/logo.png" alt="" loading="lazy"><span>{name}</span></button>'
        windows += window(slug, name, task)
    windows += dialog("guide", "Guide", guide_panes())

    status = json.loads((SITE / "status.json").read_text(encoding="utf-8"))
    ready, reserved = status["ready"], status["reserved"]
    assert set(ready + reserved) <= set(icons) - set(REQUIRED), "status.json: unknown or required platform"
    for slug in reserved:
        icons[slug] = icons[slug].replace('class="app"', 'class="app taken"').replace("</button>", f'<em>{t("Reserved", "Rezerve")}</em></button>')
    taken = set(ready + reserved)
    groups = (
        ("ready", "✓", "Ready to use", "Kullanıma hazır", tuple(ready), ("Appears here when its first pull request is merged.", "İlk pull request birleştirilince burada görünür.")),
        ("reserved", "◆", "Reserved", "Rezerve", tuple(s for s in reserved if s not in ready), ("Reserve one with your first pull request for it, or ask in the course group.", "İlk pull request’inle ya da ders grubuna yazarak rezerve et.")),
        ("", "", "Required", "Zorunlu", REQUIRED, ("Everyone does these three. They cannot be reserved.", "Herkes bu üçünü yapar. Rezerve edilemez.")),
        ("", "", "Optional, harder", "İsteğe bağlı, zor", tuple(s for s in HARD if s not in taken), None),
        ("", "", "More platforms", "Diğer platformlar", tuple(s for s in icons if s not in taken and s not in REQUIRED + HARD), None),
    )

    def group(kind: str, mark: str, en: str, tr: str, slugs: tuple, note: tuple | None) -> str:
        title = f'<span class="label {kind}">{mark} {t(en, tr)}</span>' if kind else t(en, tr)
        hint = f'<p class="note">{t(*note)}</p>' if note else ""
        return f'<h1>{title}</h1>{hint}<div class="grid">{"".join(icons[s] for s in slugs)}</div>'

    grid = "".join(group(*g) for g in groups)
    css = (SITE / "home.css").read_text(encoding="utf-8")
    script = (SITE / "home.js").read_text(encoding="utf-8")
    (out / "index.html").write_text(f"""<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>platforms-lab</title>
<style>
{css}</style>
<div class="bar"><b>platforms-lab</b><button type="button" class="guide" data-open="guide">▶ {t("Guide", "Rehber")}</button><a href="{REPO}">GitHub</a><a href="LICENSE">{t("License", "Lisans")}</a>
<span class="space">{t("Deadline 30.12.2026 23:59", "Son teslim 30.12.2026 23:59")}</span>
<span><button type="button" data-set="en">EN</button><button type="button" data-set="tr">TR</button></span></div>
<main>{grid}</main>
{windows}<script>
{script}</script>
""", encoding="utf-8")
    shutil.copy(ROOT / "LICENSE", out / "LICENSE")
    (out / ".nojekyll").touch()
    print(f"staged {len(icons)} platforms in {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
