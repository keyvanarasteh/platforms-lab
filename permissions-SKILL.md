# Permissions — short skill

This repository is one Ubuntu server. Each platform has three rooms.

| Room | Who | Mode | Meaning |
|---|---|---|---|
| `app/` | software group | 770 | The group can read, write, and enter. Others cannot enter. |
| `log/` | security group | 750 | The group can read and enter. Others cannot enter. The group cannot write. |
| `data/` | database group | 770 | The group can read, write, and enter. Others cannot enter. |

`index.html` and the gif files stay 644. The explanation page is public.

## An `ls -l` line

In a line like `drwxrwx---  dev dev  app`, the first character means a directory. Then three groups: owner, group, others. `r` reads, `w` writes, `x` enters. A dash means that right is missing.

## Commands

Lower case. The prefix is the full folder name of the platform. For `platforms/pazar-sepeti`:

```bash
sudo groupadd pazar-sepeti-dev
sudo groupadd pazar-sepeti-sec
sudo groupadd pazar-sepeti-db
sudo useradd -m -g pazar-sepeti-dev pazar-sepeti-dev
sudo useradd -m -g pazar-sepeti-sec pazar-sepeti-sec
sudo useradd -m -g pazar-sepeti-db pazar-sepeti-db
mkdir -p app log data
sudo chown -R pazar-sepeti-dev:pazar-sepeti-dev app
sudo chown -R pazar-sepeti-sec:pazar-sepeti-sec log
sudo chown -R pazar-sepeti-db:pazar-sepeti-db data
sudo chmod 770 app data
sudo chmod 750 log
```

`apply.sh` holds only these commands, one per line. No variables, pipes, or `&&`.

Do not use `chmod 777`. Do not add another user or another mode. Timers, sockets, and sudoers are out of this final.

## Türkçe

Bu depo bir Ubuntu sunucusudur. Her platformun üç odası vardır.

| Oda | Kim | Mod | Ne demek |
|---|---|---|---|
| `app/` | yazılım grubu | 770 | Grup okur, yazar, girer. Başkası giremez. |
| `log/` | güvenlik grubu | 750 | Grup okur ve girer. Başkası giremez. Grup yazamaz. |
| `data/` | veritabanı grubu | 770 | Grup okur, yazar, girer. Başkası giremez. |

`index.html` ve gif dosyaları 644 kalır.

`ls -l` satırında ilk harf klasördür. Sonra sahip, grup, diğerleri. `r` oku, `w` yaz, `x` gir. Tire o hakkın yokluğudur.

Komutlar yukarıdaki İngilizce örnekle aynıdır. Önek platform klasörünün tam adıdır (`pazar-sepeti`). `apply.sh` yalnız bu komutları içerir, her satırda bir tane. Değişken, boru ve `&&` yoktur. `chmod 777` kullanılmaz. Timer, soket ve sudoers yoktur.
