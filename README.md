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
python -m unittest -v test_recovery test_detail test_workflow test_clock test_screen test_voice test_cutaway
python test_sections.py
python test_studio.py
```

## Hata durumunda

Önce Actions özetini ve YouTube Studio’daki son videoları kontrol edin. `reserved` durumundaki kaydı ve varsa `receipt.json` bilgisini Studio ile karşılaştırın. Video yüklenmişse aynı kaydı doğrulayın. Kaydı silerek yeni üretim başlatmayın.

Sürüm geri alınacaksa ilgili kod değişikliğini ayrı bir PR ile geri alın. Yayın geçmişini ve sonradan eklenen kayıtları koruyun.

## Shorts içeriği

Bir Short en fazla bir dakikadır ve küçük bir keyif sunar: imkânsız gibi görünen bir giriş cümlesi, ardından bir veya iki şaşırtıcı bilgi ve bunların fiziksel nedeni. Kurallar `director.py` içindedir: 9–12 sahne, 95–145 kelime, en çok 60 saniye ses, tek soru, ilk üç cümlede bir sayı ve ilk görüntüye dönen bir son cümle.

- **Konu bankası:** `short_topics.json`. Her satır bir yapının tek bir küçük açısıdır: giriş iddiası, anlatılacak bilgi, nedeni, kaynak adresi ve kaynakta geçmesi gereken ifadeler (`proof`). Kaynakta bu ifadeler yoksa konu ücretsiz olarak atlanır. Kullanılan açı `Yapı · açı` adıyla kayda geçer, aynı yapı başka bir açıyla dönebilir. İsteğe bağlı `film` alanı uzun filmin adresini açıklamaya ekler. Banka bitince `research.py` içindeki makale listesi kullanılır.
- **Görüntü:** `cutaway.py`, uzun filmlerin çizim motoruyla (`films/common/eng.py`) dikey kesit animasyonu çizer. 1080x1920, 30 kare. Eski 3D bölümler `theatre.py` ile çizilmeye devam eder.
- **Hazır bölümler:** `vault.py` içindeki dört bölüm ücretsizdir ve üretim denetimden geçmezse devreye girer. `specials/burj_piles` elle hazırlanmış Burj Khalifa bölümüdür.
- **Elle başlatma:** Actions → *KarmaVibe - How It Was Built* → Run workflow, `episode` alanına `burj-khalifa`. `test_only` açıkken yalnızca önizleme üretilir. Alan boşsa ve zamanlanmış çalışmalarda sıradaki konu işlenir.

## Maliyet sınırları

Her çalışma en çok iki Claude isteği (taslak ve kısa kontrol) ve en çok iki seslendirme isteği yapar. Kayıtta her isteğin token veya bayt sayısı ile yaklaşık dolar tutarı görünür. Seslendirmede ilk seçenek kelime zamanlarını da veren Fish Audio S3 Pro’dur. OpenAI sesi yalnızca yedektir ve 6 Ocak 2027’den itibaren hiç denenmez, o tarihten sonra yedek ikinci bir Fish isteğidir. Kelime zamanları gelmezse yerel `faster-whisper` kullanılır.

Ücretsiz taslak için boş bir klasörde: `film.py plan` (`EPISODE=burj-khalifa`), `film.py draft`, `render`, `finish`. Yalnızca kareleri görmek için `cutaway.py sheet kareler.jpg`.
