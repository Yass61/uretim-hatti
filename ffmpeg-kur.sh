#!/bin/bash
# ffmpeg kurulumu: paket sunucusu yanıt vermezse iş saatlerce asılı kalmasın (27.12.2026'da Telegram gönderimi böyle takıldı)
command -v ffmpeg >/dev/null && command -v ffprobe >/dev/null && exit 0
for i in 1 2 3 4; do timeout 60 sudo apt-get -o Acquire::http::Timeout=15 update -qq; timeout 150 sudo apt-get -o Acquire::http::Timeout=15 install -y -qq ffmpeg && exit 0; sudo dpkg --configure -a; done
exit 1
