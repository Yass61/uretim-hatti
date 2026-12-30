#!/bin/bash
# Zâviye'yi ortak panele bağlar: 2 dakikalık zamanlayıcı kurar. Başka hiçbir servise, kullanıcıya ya da klasöre dokunmaz.
# Kullanım: curl -fsSL …/<sürüm>/sunucu/panel-kur.sh | sudo bash -s <sürüm>
set -euo pipefail
S="${1:?sürüm yok}"; H=/var/lib/panel/gelen/zaviye
echo "$S" | grep -Eq '^[0-9a-f]{40}$' || { echo "sürüm geçersiz"; exit 1; }
[ "$(id -u)" = 0 ] || { echo "sudo ile çalıştır"; exit 1; }
id zaviye >/dev/null || { echo "zaviye kullanıcısı yok"; exit 1; }
[ -d "$H" ] || { echo "panel klasörü yok: $H"; exit 1; }
command -v git >/dev/null || { echo "git kurulu değil"; exit 1; }
runuser -u zaviye -- test -w "$H" || { echo "zaviye kullanıcısı panel klasörüne yazamıyor"; ls -ld "$H"; exit 1; }
T=$(mktemp); trap 'rm -f "$T"' EXIT
curl -fsSL "https://raw.githubusercontent.com/Yass61/uretim-hatti/$S/sunucu/panel_durum.py" -o "$T"; python3 -m py_compile "$T"
install -d -m 0755 /usr/local/lib/zaviye-panel; install -m 0644 "$T" /usr/local/lib/zaviye-panel/panel_durum.py
cat > /etc/systemd/system/zaviye-panel.service <<'U'
[Unit]
Description=Zaviye durumunu panele yazar
After=network-online.target
Wants=network-online.target

[Service]
Type=oneshot
User=zaviye
Group=zaviye
StateDirectory=zaviye-panel
Environment=HOME=/var/lib/zaviye-panel GIT_TERMINAL_PROMPT=0 PYTHONDONTWRITEBYTECODE=1
ExecStart=/usr/bin/python3 /usr/local/lib/zaviye-panel/panel_durum.py
TimeoutStartSec=600
Nice=15
MemoryMax=300M
NoNewPrivileges=true
ProtectSystem=strict
ProtectHome=true
PrivateTmp=true
ReadWritePaths=/var/lib/panel/gelen/zaviye
U
cat > /etc/systemd/system/zaviye-panel.timer <<'U'
[Unit]
Description=Zaviye panel durumu, 2 dakikada bir

[Timer]
OnBootSec=1min
OnUnitInactiveSec=2min
AccuracySec=5s

[Install]
WantedBy=timers.target
U
systemctl daemon-reload
systemctl start zaviye-panel.service || { echo "SORUN: ilk yazım başarısız"; journalctl -u zaviye-panel -n 15 --no-pager -o cat; exit 1; }
systemctl enable -q --now zaviye-panel.timer
echo "----- bunu Claude'a yapıştır -----"
python3 - "$H/durum.json" <<'P'
import json, os, sys, time
y = sys.argv[1]; v = json.load(open(y)); s = os.stat(y)
print("dosya tamam · izin %o · %d sn önce" % (s.st_mode & 0o777, time.time() - v["zaman"]), "·", " ".join(f"{k}:{len(x)}" for k, x in v.items() if isinstance(x, list)))
P
echo "zamanlayıcı: $(systemctl is-active zaviye-panel.timer) · bot: $(systemctl is-active zaviye-bot)"
