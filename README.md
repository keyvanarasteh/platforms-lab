<div align="center">

# platforms-lab

<a href="https://keyvanarasteh.github.io/platforms-lab/">
  <img src="docs/cover.png" alt="platforms-lab" width="100%">
</a>

### [keyvanarasteh.github.io/platforms-lab](https://keyvanarasteh.github.io/platforms-lab/)

One Ubuntu server, thirty-six platforms: rooms, groups and permissions, handed in with Git.

[![ci](https://img.shields.io/github/actions/workflow/status/keyvanarasteh/platforms-lab/ci.yml?branch=master&style=for-the-badge&label=ci)](https://github.com/keyvanarasteh/platforms-lab/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/LICENSE-Apache--2.0-blue?style=for-the-badge)](LICENSE)

**İstinye Üniversitesi** · Meslek Yüksekokulu · Bilişim Güvenliği<br>
Öğr. Gör. **Keyvan Arasteh** · [GitHub](https://github.com/keyvanarasteh) · [qrofessor.com](https://qrofessor.com)

</div>

It is the final-project lab of **MYO203 Açık Kaynak İşletim Sistemleri** (İstinye Üniversitesi, 2026-2027 Fall) and a
sibling of [os-lab](https://github.com/keyvanarasteh/os-lab) and [workers-lab](https://github.com/keyvanarasteh/workers-lab).

This repository is one Ubuntu server for **Açık Kaynak İşletim Sistemleri (MYO203)** only.

English is the default. Each page has an EN | TR switch. The choice is remembered in the browser.

There are 36 platforms under `platforms/`. Each has three rooms.

| Room | Group | Mode |
|---|---|---|
| `app/` | `<platform>-dev` | 770 |
| `log/` | `<platform>-sec` | 750 |
| `data/` | `<platform>-db` | 770 |

Permissions: [permissions-SKILL.md](permissions-SKILL.md).

Each platform has `index.html`, `platform.gif` (English), and `platform.tr.gif`. Each task has `index.html`, `gorev.gif`, and `gorev.tr.gif`.

## What you do

You get **one platform of your own**. Pick a free one and reserve it in the course group before you start. [KısaYol](platforms/kisa-yol/) is the worked example and cannot be reserved.

1. **Guess:** run `python3 scripts/predict.py <platform> <student-no>`, answer `predict.txt`, run it again.
2. **Build:** write `apply.sh` and run it on your server.
3. **Mission:** do your platform's own task. Its task page under `tasks/` says what.
4. **Break and fix:** lock a door or stop your service, open it again, and say why in `why.txt`.

Fork this repository first and protect `master` in your fork: pull request required, no direct push, no force push, `ci` must pass.

In your fork, two GitHub defaults need changing:

- **Actions are off.** Open the Actions tab and enable them, or `ci` never runs.
- **A new pull request points at this repository.** Change the base repository to your own fork before you open it.

**Deadline: Wednesday 30.12.2026, 23:59 (Türkiye).**

Site: <https://keyvanarasteh.github.io/platforms-lab/>

## Your folder

```text
platforms/<platform>/students/<student-no>/predict.txt, predict.svg
platforms/<platform>/students/<student-no>/apply.sh
platforms/<platform>/students/<student-no>/task.sh, or <platform>.py and <platform>.service
platforms/<platform>/students/<student-no>/why.txt
platforms/<platform>/students/<student-no>/output.txt
```

`output.txt` must come from your own server. Identical outputs are marked as copies for every student involved.

Your platform needs at least one commit in the pull request. The message starts with `<platform>:`. That commit does not touch another platform’s `students/` path.

Do not push straight to `master`. The record is `branch-protection.json`.

Grading is not in this repository.

## Türkçe

Bu depo yalnız Açık Kaynak İşletim Sistemleri (MYO203) içindir. Sayfalar İngilizce açılır. EN | TR düğmesi Türkçeye geçer. 36 platform `platforms/` altındadır. Not scripti bu depoda değildir.

Herkesin **kendi platformu** vardır: boş bir tane seç, başlamadan önce ders grubunda rezerve et. KısaYol örnek çözümdür, rezerve edilemez. Dört adım: tahmin et, kur, platformunun görevini yap, boz ve düzelt. `predict` sorularında `dev`, `sec` ve `db` odanın sahibi değil, o grubun ikinci üyesidir.

Soru: güvenlik grubu `log` odasına yazabilir mi? Hayır: `750` okur ve girer, yazamaz; `app` ve `data` `770` olduğu için grup orada yazar.

Depoyu forkla ve kendi `master` dalını koru. Fork’ta Actions sekmesinden Actions’ı aç. Pull Request açarken hedef depo olarak bu depoyu değil kendi fork’unu seç. Teslim edilecek dosyalar platformunun görev sayfasındadır. `output.txt` kendi sunucundan alınır; aynı çıktıyı veren herkes kopya işaretlenir.

## Platforms

| Folder | Name |
|---|---|
| `platforms/pazar-sepeti` | PazarSepeti |
| `platforms/kapiya-tabak` | KapıyaTabak |
| `platforms/serit-cagir` | ŞeritÇağır |
| `platforms/gece-nobet` | GeceNöbet |
| `platforms/saat-kulesi` | SaatKulesi |
| `platforms/uc-kapi` | ÜçKapı |
| `platforms/yesil-kilit` | YeşilKilit |
| `platforms/uzak-masa` | UzakMasa |
| `platforms/posta-kulesi` | PostaKulesi |
| `platforms/yedek-sandik` | YedekSandık |
| `platforms/gece-defter` | GeceDefter |
| `platforms/mavi-raf` | MaviRaf |
| `platforms/ada-pazar` | AdaPazar |
| `platforms/iz-garaj` | İzGaraj |
| `platforms/kuzey-pazar` | KuzeyPazar |
| `platforms/sari-serit` | SarıŞerit |
| `platforms/ev-depo` | EvDepo |
| `platforms/bulut-raf` | BulutRaf |
| `platforms/sessiz-hat` | SessizHat |
| `platforms/oda-servis` | OdaServis |
| `platforms/beyaz-liste` | BeyazListe |
| `platforms/kisa-yol` | KısaYol |
| `platforms/derin-raf` | DerinRaf |
| `platforms/vitrin-kapi` | VitrinKapı |
| `platforms/isim-kapi` | İsimKapı |
| `platforms/acilis-hat` | AçılışHat |
| `platforms/yavas-saat` | YavaşSaat |
| `platforms/yesil-hat` | YeşilHat |
| `platforms/uzak-raf` | UzakRaf |
| `platforms/log-avlu` | LogAvlu |
| `platforms/paket-avlu` | PaketAvlu |
| `platforms/net-kapi` | NetKapı |
| `platforms/gun-tabak` | GünTabak |
| `platforms/mavi-kapi` | MaviKapı |
| `platforms/tek-raf` | TekRaf |
| `platforms/komut-avlu` | KomutAvlu |

## Publish the site

```bash
scripts/deploy-page.sh --dry-run            # stage into build-pages/, push nothing
scripts/deploy-page.sh --repo OWNER/NAME    # push the gh-pages branch and turn on Pages
```

Student folders are not published to the site.

## License

Apache License 2.0. See [LICENSE](LICENSE).
