<img src="docs/cover.png" alt="platforms-lab" width="100%">

# platforms-lab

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

1. Fork this repository and protect `master` in your fork: pull request required, no direct push, no force push, `ci` must pass.
2. Do the three required platforms: [PazarSepeti](platforms/pazar-sepeti/), [KapıyaTabak](platforms/kapiya-tabak/), [ŞeritÇağır](platforms/serit-cagir/).
3. Optional, harder: [GeceNöbet](platforms/gece-nobet/), [SaatKulesi](platforms/saat-kulesi/), [ÜçKapı](platforms/uc-kapi/), [YeşilKilit](platforms/yesil-kilit/), [UzakMasa](platforms/uzak-masa/).
4. Open each platform's task page under `tasks/`. It lists the files and commands.
5. On the three required platforms, write `predict.txt` before `apply.sh`. `python3 scripts/predict.py <platform> <student-no>` prints the nine lines, then draws `predict.svg`.

In your fork, two GitHub defaults need changing:

- **Actions are off.** Open the Actions tab and enable them, or `ci` never runs.
- **A new pull request points at this repository.** Change the base repository to your own fork before you open it.

**Deadline: Wednesday 30.12.2026, 23:59 (Türkiye).**

Site: <https://keyvanarasteh.github.io/platforms-lab/>

## Your folder

```text
platforms/<platform>/students/<student-no>/apply.sh
platforms/<platform>/students/<student-no>/output.txt
platforms/<platform>/students/<student-no>/   + the task files on the task page
```

`output.txt` must come from your own server. Identical outputs are marked as copies for every student involved.

Each task needs at least one commit in the pull request. The message starts with `<platform>:`. That commit does not touch another platform’s `students/` path.

Do not push straight to `master`. The record is `branch-protection.json`.

Grading is not in this repository.

## Türkçe

Üç zorunlu platformda `apply.sh` dosyasından önce `predict.txt` yazılır. `python3 scripts/predict.py <platform> <numara>` dokuz satırı basar, ikinci çalıştırmada `predict.svg` çizer. `dev`, `sec` ve `db` odanın sahibi değil, o grubun ikinci üyesidir.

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

## Türkçe

Bu depo yalnız Açık Kaynak İşletim Sistemleri (MYO203) içindir. Sayfalar İngilizce açılır. EN | TR düğmesi Türkçeye geçer. 36 platform `platforms/` altındadır. Not scripti bu depoda değildir.

Depoyu forkla ve kendi `master` dalını koru. Fork’ta Actions sekmesinden Actions’ı aç. Pull Request açarken hedef depo olarak bu depoyu değil kendi fork’unu seç. Son tarih: 30.12.2026 Çarşamba 23:59. Üç platform zorunludur: PazarSepeti, KapıyaTabak, ŞeritÇağır. GeceNöbet, SaatKulesi, ÜçKapı, YeşilKilit ve UzakMasa isteğe bağlı zor görevlerdir. Teslim edilecek dosyalar her görev sayfasındadır. `output.txt` kendi sunucundan alınır; aynı çıktıyı veren herkes kopya işaretlenir.

## Publish the site

```bash
scripts/deploy-page.sh --dry-run            # stage into build-pages/, push nothing
scripts/deploy-page.sh --repo OWNER/NAME    # push the gh-pages branch and turn on Pages
```

Student folders are not published to the site.

## License

Apache License 2.0. See [LICENSE](LICENSE).
