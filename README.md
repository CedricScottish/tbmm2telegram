# Canlı Yayın – Telegram'a Otomatik Konuşma Metni Aktarımı

Canlı yayınındaki konuşmaları otomatik olarak metne dönüştürüp belirlenen bir Telegram grubuna gönderen Python tabanlı bir uygulamadır.

Uygulama, canlı yayının sesini FFmpeg ile WAV segmentlerine ayırır. Oluşturulan ses dosyaları OpenAI Whisper'ın `medium` modeliyle yazıya çevrilir ve elde edilen metin Telegram Bot API üzerinden gruba iletilir.

## Özellikler

- Canlı HLS yayınından ses kaydı alma.
- Yayını 60 saniyelik WAV segmentlerine ayırma.
- Stereo, 44.1 kHz, 16-bit PCM WAV çıktısı üretme.
- Kayıt klasörünü sürekli izleme.
- Whisper `medium` modeliyle konuşmayı metne dönüştürme.
- Oluşturulan metni `.txt` dosyası olarak saklama.
- Metni Telegram botu aracılığıyla belirlenen gruba gönderme.
- Whisper modeli yerel önbellekte bulunduğunda modeli yeniden indirmeden yükleme.

## Çalışma Mimarisi

Uygulama iki ayrı Python betiğinden oluşur:

| Dosya | Görevi |
|---|---|
| `segment.py` |  TV canlı yayınını FFmpeg ile alır ve 60 saniyelik WAV dosyaları oluşturur. |
| `transcribe.py` | `KAYITLAR` klasörünü izler, WAV dosyalarını Whisper ile metne çevirir, TXT dosyasını kaydeder ve metni Telegram grubuna gönderir. |

### İş akışı

```text
    Canlı Yayını (HLS)
          |
          v
       FFmpeg
          |
          v
  60 saniyelik WAV segmentleri
          |
          v
      KAYITLAR/
          |
          v
    Klasör izleme
          |
          v
   Dosya boyutu kontrolü
          |
          v
  OpenAI Whisper (medium)
          |
          v
      TXT dosyası
          |
          v
     Telegram Bot API
          |
          v
   Telegram grubu
```

## Gereksinimler

- Python 3
- FFmpeg
- İnternet bağlantısı (canlı yayına erişim, Telegram'a mesaj gönderimi ve Whisper modelinin ilk indirilmesi için)
- Telegram botu ve mesaj gönderilecek grup
- Whisper `medium` modelinin çalışabilmesi için yeterli RAM ve işlem gücü

> Not: Whisper modeli yerel önbellekte bulunuyorsa modelin tekrar indirilmesi gerekmez. Ancak canlı yayın ve Telegram aktarımı internet bağlantısı gerektirir.

