# KarmaVibe

Yapıların nasıl inşa edildiğini ve mekanizmaların nasıl çalıştığını anlatan kısa belgeseller üretir. `plan.py` kayıtları kontrol eder. Güncel `youtube.py` kanal denetimini, önizleme yolunu ve onaylı yüklemeyi yönetir. Geçmiş `.karmavibe/history.json` içinde tutulur.

## Otomatik yayın

Aktif iş akışı [`generate-short.yml`](.github/workflows/generate-short.yml). Zamanlar kontrol ve başlangıç hedefleridir. GitHub gecikmesi ve işleme süresi yayını geciktirebilir.

Günde iki yayın penceresi var. New York yaz saatine geçtiğinde Türkiye karşılıkları bir saat erkene gelir. +1 ertesi günü gösterir.

| New York saati | UTC | Türkiye |
| --- | --- | --- |
| 08:00 kış | 13:00 | 16:00 |
| 19:00 kış | 00:00 +1 | 03:00 +1 |
| 08:00 yaz | 12:00 | 15:00 |
| 19:00 yaz | 23:00 | 02:00 +1 |

GitHub, New York saatiyle 02:31, 05:11, 08:11, 13:11, 16:11, 19:11 zamanlarında kontrol başlatır. Erken başlayan iş, videoyu gizli yükler ve hedef saati YouTube’a iletir. Yalnızca YouTube aynı saati doğrularsa kayıt `scheduled` olur. Açık pencereye geç yetişen video hemen yayımlanır. Her kontrol yeni video üretme veya yayımlama izni vermez.

## Uzun filmler: 3 günde bir

`films/` klasörü, dev yapıları kesit animasyonuyla anlatan 10–13 dakikalık İngilizce filmleri üretir. Shorts sisteminden ayrıdır, onun saatlerini ve kayıtlarını etkilemez.

- **Sıra:** `films/queue.json`. Her film kendi klasöründedir. Yeni film hazırlama kuralları `films/GUIDE.md` içindedir.
- **Ses:** [`film-voice.yml`](.github/workflows/film-voice.yml) metni bir kez Fish Audio S3 Pro ile okutur ve `film-assets` dalında saklar. Metin değişmedikçe yeniden ücret oluşmaz. Film başına yaklaşık 0,15 dolar tutar, üst sınır 0,24 dolardır.
- **Yayın:** [`publish-film.yml`](.github/workflows/publish-film.yml) günde üç kez kontrol eder. Son filmin üzerinden 3 gün geçtiyse sıradakini çizer, gizli yükler, YouTube onu New York saatiyle 14.00’te (Türkiye 22.00, New York yaz saatinde 21.00) açar. Yapay zekâ metin veya görsel servisi kullanılmaz.
- **Kayıt:** `film-log` dalındaki `films.json`. `reserved` durumunda kalan bir film kendiliğinden yeniden yüklenmez. Önce YouTube Studio’ya bakın.
- **Elle başlatma:** Actions → *KarmaVibe films* → Run workflow. `publish` kapalıysa yalnızca önizleme üretir.
- Kuyrukta 2 veya daha az film kalınca iş akışı uyarı verir.

## Kurulum

Python 3.12, FFmpeg, Cairo, DejaVu, libsndfile ve EGL/OpenGL gerekir. Ayrıntılı kurulum adımları iş akışında bulunur. GitHub’da **Settings → Secrets and variables → Actions** altında aşağıdaki adları kullanın.

- Secrets — `ANTHROPIC_API_KEY`, `FISH_API_KEY`, `FISH_VOICE_ID`, `OPENAI_API_KEY`, `YOUTUBE_CLIENT_ID`, `YOUTUBE_CLIENT_SECRET`, `YOUTUBE_REFRESH_TOKEN`
- Variables — `CLAUDE_MODEL`, `FISH_MODEL`, `YOUTUBE_PRIVACY`

Python bağımlılıkları güncel belgesel akışına aittir. Anlatım servislerine mevcut HTTP istemcisi üzerinden erişilir. Eski deneme dosyaları arşiv amacıyla korunur. `test_ai.py` gerçek servis çağrısı yapabildiğinden çevrimdışı testlere dahil değildir.

## Yerel kontrol

Ayrı bir Python ortamında proje kökünden çalıştırın. Testler yayın yapmaz. Canlı iş akışını deneme amacıyla başlatmayın.

```sh
python -m pip install -r requirements.txt
python -m unittest -v test_recovery test_detail test_workflow test_clock test_screen
python test_sections.py
python test_studio.py
```

## Hata durumunda

Önce Actions özetini ve YouTube Studio’daki son videoları kontrol edin. `reserved` durumundaki kaydı ve varsa `receipt.json` bilgisini Studio ile karşılaştırın. Video yüklenmişse aynı kaydı doğrulayın. Kaydı silerek yeni üretim başlatmayın.

Sürüm geri alınacaksa ilgili kod değişikliğini ayrı bir PR ile geri alın. Yayın geçmişini ve sonradan eklenen kayıtları koruyun.

## Anlatım derinliği

V10, video süresini konuya göre belirler. Sabit 54–60 saniye hedefi yoktur. Senaryo ve görsel plan 15–21 sahneye genişleyebilir. Kurulumda taban veya taşıyıcı parça, gerçek bağlantı şekli ve fiziksel işlevi; ardından mekanizmanın çalışma biçimi anlatımda bulunmalıdır. Teknik üst sınırlar 360 kelime ve 175 saniye işlenmiş seslendirmedir. Ses bu sınırı aşarsa video kesilmez, hızlandırılmaz veya eksik olarak yayımlanmaz. Mevcut iki model çağrısı ve TTS akışı korunur.

Girişte tek soru ve kısa bir fiziksel gösterim kullanılır. Sonuç, mekanizmayı çalışırken gösterir. Kelime zamanlarından üretilen küçük cümle grupları sahneyi açık bırakır. Yeni bölümlerde Notre-Dame’ın su tahliyesi ile Manş Tüneli’nin servis yolu ve sızdırmazlık sistemi kesitlerle anlatılır.
