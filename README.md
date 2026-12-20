# TBMM TV Canlı Yayın – Telegram'a Otomatik Konuşma Metni Aktarımı

TBMM TV canlı yayınındaki konuşmaları otomatik olarak metne dönüştürüp belirlenen bir Telegram grubuna gönderen Python tabanlı bir uygulamadır.

Uygulama, canlı yayının sesini FFmpeg ile WAV segmentlerine ayırır. Oluşturulan ses dosyaları OpenAI Whisper'ın `medium` modeliyle yazıya çevrilir ve elde edilen metin Telegram Bot API üzerinden gruba iletilir.

## Özellikler

- TBMM TV canlı HLS yayınından ses kaydı alma.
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
| `segment.py` | TBMM TV canlı yayınını FFmpeg ile alır ve 60 saniyelik WAV dosyaları oluşturur. |
| `transcribe.py` | `KAYITLAR` klasörünü izler, WAV dosyalarını Whisper ile metne çevirir, TXT dosyasını kaydeder ve metni Telegram grubuna gönderir. |

### İş akışı

```text
TBMM TV Canlı Yayını (HLS)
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

## Kurulum

### 1. Depoyu klonlayın

```bash
git clone https://github.com/KULLANICI_ADI/REPO_ADI.git
cd REPO_ADI
```

`KULLANICI_ADI` ve `REPO_ADI` alanlarını kendi GitHub kullanıcı adınız ve depo adınızla değiştirin.

### 2. FFmpeg kurun

FFmpeg'in sisteminizde kurulu ve komut satırından erişilebilir olması gerekir.

Kurulumu kontrol edin:

```bash
ffmpeg -version
```

Linux (Debian/Ubuntu):

```bash
sudo apt update
sudo apt install ffmpeg
```

Windows için FFmpeg'i resmi dağıtım kaynaklarından kurup `PATH` ortam değişkenine ekleyin.

### 3. Python bağımlılıklarını kurun

```bash
pip install openai-whisper requests
```

Whisper kurulumu PyTorch bağımlılıklarını da beraberinde getirir. İşletim sisteminize ve donanımınıza uygun PyTorch kurulumu için [PyTorch kurulum sayfasını](https://pytorch.org/get-started/locally/) inceleyebilirsiniz.

## Yapılandırma

### `segment.py`

Dosyanın başındaki ayarlar üzerinden yayın adresi, kayıt klasörü ve segment süresi değiştirilebilir:

```python
STREAM_URL = "https://meclistv-live.ercdn.net/meclistv/meclistv.m3u8"

OUTPUT_DIR = "KAYITLAR"
SEGMENT_DURATION = 60
FFMPEG = "ffmpeg"
```

- `STREAM_URL`: Ses kaydının alınacağı canlı yayın adresi.
- `OUTPUT_DIR`: WAV ve TXT dosyalarının tutulacağı klasör.
- `SEGMENT_DURATION`: Her ses segmentinin süresi (saniye).
- `FFMPEG`: FFmpeg çalıştırılabilir dosyasının adı veya tam yolu.

### `transcribe.py`

Telegram bot bilgilerini ve izlenecek klasörü yapılandırın:

```python
WATCH_DIR = "KAYITLAR"
MODEL_NAME = "medium"
WHISPER_CACHE = Path.home() / ".cache" / "whisper"

TARGET_SIZE = 10 * 1024 * 1024

BOT_TOKEN = "TELEGRAM_BOT_TOKEN"
GROUP_CHAT_ID = "TELEGRAM_GROUP_CHAT_ID"
```

- `WATCH_DIR`: WAV dosyalarının bulunduğu klasör.
- `MODEL_NAME`: Kullanılacak Whisper modeli.
- `WHISPER_CACHE`: Whisper modelinin yerel önbellek dizini.
- `TARGET_SIZE`: Betiğin transkripsiyon öncesinde beklediği dosya boyutu (10 MB).
- `BOT_TOKEN`: Telegram botunun erişim anahtarı.
- `GROUP_CHAT_ID`: Mesajların gönderileceği Telegram grup kimliği.

**Güvenlik:** Gerçek bot token'ınızı GitHub'a yüklemeyin. Token'ı ortam değişkeni veya Git tarafından izlenmeyen yerel bir yapılandırma dosyası üzerinden kullanmanız önerilir. Depoyu yayımlamadan önce kaynak kodda gerçek token veya özel grup bilgisi bulunmadığını kontrol edin. Daha önce yanlışlıkla yayımlanan bir token varsa BotFather üzerinden yenileyin.

### Telegram botu hazırlığı

1. Telegram'da `@BotFather` üzerinden bir bot oluşturun.
2. Bot token'ını alın.
3. Botu mesaj gönderilecek Telegram grubuna ekleyin.
4. Gerekli grup izinlerini verin.
5. Grubun `chat_id` bilgisini belirleyin.
6. Bu bilgileri `transcribe.py` içindeki ilgili ayarlara girin.

## Çalıştırma

Uygulama iki ayrı süreç olarak çalıştırılmalıdır.

### 1. Canlı yayın kaydını başlatın

Bir terminal açarak:

```bash
python segment.py
```

Bu betik canlı yayını kaydetmeye ve `KAYITLAR` klasöründe WAV segmentleri oluşturmaya başlar.

### 2. Transkripsiyon ve Telegram aktarımını başlatın

İkinci bir terminal açarak:

```bash
python transcribe.py
```

Bu betik kayıt klasörünü izler. Uygun boyuta ulaşan WAV dosyalarını Whisper ile metne dönüştürür, aynı isimli TXT dosyasını oluşturur ve metni Telegram grubuna gönderir.

Her iki süreç de `CTRL + C` ile durdurulabilir.

## Çıktı Örneği

Çalışma sırasında `KAYITLAR` klasöründe aşağıdaki gibi dosyalar oluşur:

```text
KAYITLAR/
├── segment_0000.wav
├── segment_0000.txt
├── segment_0001.wav
├── segment_0001.txt
├── segment_0002.wav
├── segment_0002.txt
└── ...
```

WAV dosyaları ses kayıtlarını, TXT dosyaları ise Whisper tarafından oluşturulan metinleri içerir.

## Önemli Teknik Notlar

- `segment.py` FFmpeg'i harici bir süreç olarak çalıştırır. FFmpeg'in kurulu olması ve sistem `PATH` değişkeninde bulunması gerekir.
- `transcribe.py`, WAV dosyasının boyutu 10 MB'a ulaşana kadar bekler. Bu eşik mevcut segment süresi ve ses formatı dikkate alınarak belirlenmiştir.
- Transkripsiyon işlemi `fp16=False` parametresiyle çalıştırılır. Bu tercih GPU kullanılmadığı durumlarda uyumluluk açısından yararlıdır; ancak işlem süresini uzatabilir.
- `medium` modeli donanıma bağlı olarak kayda değer RAM ve işlem gücü kullanır. Daha düşük donanımlarda farklı bir Whisper modeli tercih edilebilir.
- Telegram Bot API'nin mesaj uzunluğu sınırları vardır. Çok uzun transkripsiyonlarda mesajın gönderimi başarısız olabilir; mevcut kod mesajı parçalara bölmez.
- Mevcut klasör izleme mekanizması aynı çalışma oturumunda gördüğü dosyaları `already_seen` kümesinde tutar. Betik yeniden başlatıldığında bu bilgi sıfırlanır.
- Program, ses dosyalarını ve transkripsiyonları otomatik olarak silmez. Disk alanını takip etmek gerekir.

## Lisans ve Kullanım

Bu depo, TBMM TV canlı yayın sesinin kaydedilmesi, konuşmaların metne dönüştürülmesi ve Telegram üzerinden aktarılması için hazırlanmıştır.

Yayın akışının kaydedilmesi, işlenmesi ve metinlerin paylaşılması sırasında ilgili yayın koşullarına, telif haklarına ve yürürlükteki mevzuata uyulmalıdır.

Bu proje TBMM'nin resmî bir uygulaması değildir; bağımsız bir yazılım çalışmasıdır.
