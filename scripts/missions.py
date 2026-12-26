#!/usr/bin/env python3
"""The four steps of every platform, built from scripts/site/missions.json.

Run it after changing the data: it rewrites the "What to submit" part of every task page.
The grader in the ISU repo keeps its own copy of the data and the same rules.
"""
from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "scripts" / "site" / "missions.json").read_text(encoding="utf-8"))
EXAMPLE = "kisa-yol"
SERVICE_TASKS = ("acilis-servisi", "ag-bekle")
ROOM_OWNERS = (("app", "dev", "770"), ("log", "sec", "750"), ("data", "db", "770"))


def task_of(slug: str) -> str:
    return next(p.name for p in (ROOT / "platforms" / slug / "tasks").iterdir() if p.is_dir())


def commands(slug: str) -> list[str]:
    """What task.sh holds for a platform that has no service."""
    task, value, note = task_of(slug), DATA[slug]["value"], f"{slug}.txt"
    apt = ["sudo apt update", "sudo apt upgrade"]
    return {
        "apt-sira": [*apt, f"sudo apt install -y {value}", f"dpkg -s {value}"],
        "saat-apt": ["sudo timedatectl set-timezone Europe/Istanbul", *apt, f"TZ={value.split()[0]} date"],
        "dns-ssh": [f"nslookup {value}", "systemctl status ssh"],
        "okul-dns": ["resolvectl status", f"nslookup {value}", "systemctl status ssh"],
        "remote-ssh": ["ssh ubuntu@ip", "echo $SSH_CONNECTION", f"echo {value} > {note}", f"cat {note}"],
        "ufw-deneme": ["sudo ufw disable", "sudo ufw status", "systemctl status ssh",
                       f"sudo ufw allow {value}/tcp", "sudo ufw show added"],
    }.get(task, [])


def locked_door(slug: str) -> tuple[str, str, str]:
    """The room this platform locks in step four: room, owning team, mode."""
    return ROOM_OWNERS[sorted(DATA).index(slug) % 3]


def break_commands(slug: str) -> list[str]:
    if task_of(slug) in SERVICE_TASKS:
        return [f"sudo systemctl stop {slug}", f"systemctl is-active {slug}",
                f"sudo systemctl start {slug}", f"systemctl is-active {slug}"]
    room, team, mode = locked_door(slug)
    path, user = f"/tmp/{slug}/{room}", f"{slug}-{team}"
    return [f"sudo mkdir -p {path}", f"sudo chown {user}:{user} {path}", f"sudo chmod 000 {path}",
            f"sudo -u {user} ls {path}", f"sudo chmod {mode} {path}", f"sudo -u {user} ls -ld {path}"]


def mission_lines(slug: str, number: str) -> list[tuple[str, str]]:
    """(English, Turkish) sentences that say what step three is."""
    d, task = DATA[slug], task_of(slug)
    lines = [(d["en"], d["tr"])]
    if task in SERVICE_TASKS:
        word = d["value"]
        lines.append((f"<code>{slug}.py</code> prints <code>ayakta {number} {word}</code>; <code>{slug}.service</code> starts it at boot.",
                      f"<code>{slug}.py</code> <code>ayakta {number} {word}</code> yazdırır; <code>{slug}.service</code> açılışta başlatır."))
        if task == "ag-bekle":
            lines.append(("The service comes <code>After</code> and <code>Wants</code> <code>network-online.target</code>.",
                          "Servis <code>network-online.target</code> için hem <code>After</code> hem <code>Wants</code> yazar."))
    else:
        lines.append(("<code>task.sh</code> holds these commands, one per line:", "<code>task.sh</code> şu komutları her satırda bir tane içerir:"))
    return lines


def break_lines(slug: str) -> list[tuple[str, str]]:
    if task_of(slug) in SERVICE_TASKS:
        return [("Stop your service, see that it is down, start it again.", "Servisini durdur, durduğunu gör, yeniden başlat.")]
    room = locked_door(slug)[0]
    return [(f"Lock your <code>{room}/</code> door so that even its owner is refused, then open it again.",
             f"<code>{room}/</code> kapını sahibi bile giremeyecek şekilde kilitle, sonra yeniden aç.")]


WHY_JOB = {
    "acilis-servisi": ("A shop that does not come back when the machine boots is closed in the morning.", "Makine açılınca geri gelmeyen dükkân, sabah kapalıdır."),
    "ag-bekle": ("The night guard cannot report before the network is up.", "Gece nöbetçisi ağ açılmadan rapor veremez."),
    "apt-sira": ("Installing from yesterday's list fetches the old package. Update the list first.", "Dünün listesinden kurmak eski paketi getirir. Önce liste yenilenir."),
    "saat-apt": ("A wrong clock stamps the install at the wrong hour. Set the clock first.", "Yanlış saat, kurulumu yanlış saate yazar. Önce saat."),
    "dns-ssh": ("A name is not an address. Look the name up, then ask the SSH service.", "Ad, adres değildir. Önce ad çözülür, sonra SSH servisine bakılır."),
    "okul-dns": ("The school's resolver and a public name are not the same door.", "Okulun çözümleyicisi ile dışarıdaki ad aynı kapı değildir."),
    "remote-ssh": ("A remote door does not open until it is accepted. Read the script before you run it. Your own server, reached by a key you already set, is a different door.", "Uzak kapı kabul edilmeden açılmaz. Betiği çalıştırmadan oku. Önceden kurduğun anahtarla kendi sunucuna girmen ayrı kapıdır."),
    "ufw-deneme": ("Switching the wall off is a trial, not the lasting setup. SSH stays up so you are not locked out.", "Duvarı kapatmak denemedir, kalıcı hal değildir. SSH açık kalır; kapıda kalmayasın."),
}

QUESTION = ("Question: who may enter, and who may write?",
            "Soru: kim girer, kim yazar?")

ROOMS_BLOCK = """<!-- rooms -->
<p class="en">Why three rooms: software works in its own room, the security notebook can be read and must not be scribbled in, and the database has its own drawer. The guard at the lobby and the lock on the room are two different things.</p>
<p class="tr" hidden>Üç oda neden var: yazılım kendi odasında çalışır, güvenlik defteri okunur ama karalanmaz, veritabanının kendi çekmecesi vardır. Holdaki görevli ile odanın kilidi ayrı şeydir.</p>
<!-- /rooms -->
"""

WHY = ("Write one sentence in <code>why.txt</code>, in your own words: why was it refused, or why did it stop, and what fixed it?",
       "<code>why.txt</code> içine kendi cümlenle yaz: neden reddedildi ya da durdu, ne düzeltti?")


def block(slug: str) -> str:
    """The part of a task page between the marker comments."""
    number = "&lt;student-no&gt;"
    service = task_of(slug) in SERVICE_TASKS
    run = [f"echo {number} {slug}", "date", "hostname"]
    run += [f"sudo systemctl enable --now {slug}", f"systemctl is-enabled {slug}", f"journalctl -u {slug} -n 5"] if service else commands(slug)
    pre = lambda items: "<pre>" + "\n".join(items if not items or items[0].startswith("echo &lt;") else [html.escape(c, quote=False) for c in items]) + "</pre>"
    out = []
    for lang, i, hidden in (("en", 0, ""), ("tr", 1, " hidden")):
        p = lambda pair: f'<p class="{lang}"{hidden}>{pair[i]}</p>'
        h = lambda en, tr: f'<h2 class="{lang}"{hidden}>{(en, tr)[i]}</h2>'
        folder = f"platforms/{slug}/students/{'&lt;student-no&gt;' if lang == 'en' else '&lt;numara&gt;'}/"
        out.append("\n".join([
            f'<div class="{lang}"{hidden}>',
            h("Why this job", "Bu iş neden"),
            p(WHY_JOB[task_of(slug)]),
            p(QUESTION),
            h("1. Guess", "1. Tahmin"),
            p((f"Run <code>python3 scripts/predict.py {slug} &lt;student-no&gt;</code>, answer <code>predict.txt</code>, run it again.",
               f"<code>python3 scripts/predict.py {slug} &lt;numara&gt;</code> çalıştır, <code>predict.txt</code> dosyasını cevapla, tekrar çalıştır.")),
            h("2. Build", "2. Kur"),
            p(("Write <code>apply.sh</code> (the three rooms) and run it on your server with <code>sudo bash apply.sh</code>.",
               "<code>apply.sh</code> (üç oda) yaz ve sunucunda <code>sudo bash apply.sh</code> ile çalıştır.")),
            h("3. Mission", "3. Görev"),
            *[p(line) for line in mission_lines(slug, number)],
            pre(run[3:]) if not service else "",
            h("4. Break and fix", "4. Boz ve düzelt"),
            *[p(line) for line in break_lines(slug)],
            p(WHY),
            h("What to submit", "Ne teslim edilir"),
            p((f"In <code>{folder}</code>: <code>predict.txt</code>, <code>predict.svg</code>, <code>apply.sh</code>, "
               + (f"<code>{slug}.py</code>, <code>{slug}.service</code>" if service else "<code>task.sh</code>")
               + ", <code>why.txt</code> and <code>output.txt</code>.",
               f"<code>{folder}</code> içinde: <code>predict.txt</code>, <code>predict.svg</code>, <code>apply.sh</code>, "
               + (f"<code>{slug}.py</code>, <code>{slug}.service</code>" if service else "<code>task.sh</code>")
               + ", <code>why.txt</code> ve <code>output.txt</code>.")),
            p(("<code>output.txt</code> is one recording of these, on your own server:", "<code>output.txt</code> kendi sunucunda bunların tek kaydıdır:")),
            "</div>",
        ]))
    record = ["export SYSTEMD_PAGER=cat", "script output.txt", *run, *break_commands(slug), "exit"]
    if task_of(slug) == "remote-ssh":
        record.insert(-1 - len(break_commands(slug)), "exit")
    out.append("<pre>" + "\n".join(c if "&lt;" in c else html.escape(c, quote=False) for c in record) + "</pre>")
    return "<!-- steps -->\n" + "\n".join(x for x in out if x) + "\n<!-- /steps -->"


def rewrite(slug: str) -> None:
    page = ROOT / "platforms" / slug / "tasks" / task_of(slug) / "index.html"
    text = page.read_text(encoding="utf-8")
    if "<!-- steps -->" in text:
        start, end = text.index("<!-- steps -->"), text.index("<!-- /steps -->") + len("<!-- /steps -->")
    else:
        start = text.index('<h2 class="en">What to submit</h2>') if 'What to submit</h2>' in text else text.index("</main>")
        end = text.index("</main>")
        block_text = block(slug) + "\n"
        page.write_text(text[:start] + block_text + text[end:], encoding="utf-8")
        return
    page.write_text(text[:start] + block(slug) + text[end:], encoding="utf-8")


def rooms(slug: str) -> None:
    """Put the three-room question on the platform page, once, above its picture."""
    page = ROOT / "platforms" / slug / "index.html"
    text = page.read_text(encoding="utf-8")
    if "<!-- rooms -->" not in text:
        assert '<img src="platform.gif"' in text, slug
        page.write_text(text.replace('<img src="platform.gif"', ROOMS_BLOCK + '<img src="platform.gif"', 1), encoding="utf-8")


if __name__ == "__main__":
    for name in DATA:
        rewrite(name)
        rooms(name)
    print(f"rewrote {len(DATA)} task pages")
