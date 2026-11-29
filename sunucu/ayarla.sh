#!/bin/bash
# /etc/zaviye/ortam dosyasını sorarak doldurur. Yazdıkların ekranda görünmez, hiçbir yere kaydedilmez.
set -euo pipefail
[ "$(id -u)" = 0 ] || { echo "sudo ile çalıştır: sudo bash ayarla.sh"; exit 1; }
read -r -s -p "Zâviye botunun token'ı (BotFather'dan; yapıştırıp Enter): " TOKEN; echo
curl -fsS "https://api.telegram.org/bot${TOKEN}/getMe" >/dev/null || { echo "Token geçersiz görünüyor, baştan dene."; exit 1; }
curl -fsS "https://api.telegram.org/bot${TOKEN}/deleteWebhook" >/dev/null
echo "Token doğru. Şimdi Telegram'da Zâviye botunu aç ve ona 'merhaba' yaz, sonra buraya dönüp Enter'a bas."
read -r -p "Yazdın mı? Enter: " _
SOHBET=$(curl -fsS "https://api.telegram.org/bot${TOKEN}/getUpdates" | python3 -c "
import sys,json
r=json.load(sys.stdin)['result']
ids=[u['message']['chat']['id'] for u in r if 'message' in u and u['message']['chat']['type']=='private']
print(ids[-1] if ids else '')")
[ -n "$SOHBET" ] || { echo "Mesaj bulunamadı. Bota yazdığından emin ol ve betiği yeniden çalıştır."; exit 1; }
echo "Sohbet numarası bulundu."
read -r -s -p "GitHub token'ı (github_pat_... ile başlar; yapıştırıp Enter): " GH; echo
CODE=$(curl -s -o /dev/null -w '%{http_code}' -H "Authorization: Bearer $GH" https://api.github.com/repos/Yass61/uretim-hatti/actions/workflows)
[ "$CODE" = 200 ] || { echo "GitHub token çalışmadı (kod $CODE). Actions ve Contents izinlerini kontrol et."; exit 1; }
umask 077
printf 'TELEGRAM_BOT_TOKEN=%s\nTELEGRAM_CHAT_ID=%s\nGITHUB_TOKEN=%s\nGITHUB_DEPO=Yass61/uretim-hatti\n' "$TOKEN" "$SOHBET" "$GH" > /etc/zaviye/ortam
chown root:root /etc/zaviye/ortam; chmod 0600 /etc/zaviye/ortam
systemctl enable --now zaviye-bot
sleep 3
systemctl is-active zaviye-bot && echo "Bot çalışıyor." 
journalctl -u zaviye-bot -n 8 --no-pager
