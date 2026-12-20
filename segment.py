import subprocess
import os

# ===========================
# AYARLAR
# ===========================

STREAM_URL = "https://meclistv-live.ercdn.net/meclistv/meclistv.m3u8"

OUTPUT_DIR = "KAYITLAR"        # Segmentlerin kaydedileceği klasör
SEGMENT_DURATION = 60          # saniye cinsinden segment uzunluğu
FFMPEG = "ffmpeg"              # ffmpeg sistem PATH içinde ise böyle bırakın

# ===========================
# KESİNTİSİZ SEGMENT KAYDEDİCİ
# ===========================

def start_lossless_wav_segment_recorder():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    output_pattern = os.path.join(OUTPUT_DIR, "segment_%04d.wav")

    print("\n▶ Kesintisiz WAV kayıt başlıyor...")
    print("CTRL + C ile durdurabilirsiniz.\n")

    command = [
        FFMPEG,
        "-i", STREAM_URL,          # canlı stream
        "-vn",                     # video alma
        "-acodec", "pcm_s16le",    # WAV formatı - kayıpsız PCM
        "-ar", "44100",            # örnekleme hızı
        "-ac", "2",                # stereo
        "-f", "segment",           # segment çıkışı
        "-segment_time", str(SEGMENT_DURATION),
        "-reset_timestamps", "1",  # her segmenti sıfırdan başlat
        output_pattern
    ]

    # FFmpeg tek işlem olarak sürekli çalışır → kesinti yok.
    subprocess.run(command)


# ===========================
# ÇALIŞTIR
# ===========================

if __name__ == "__main__":
    try:
        start_lossless_wav_segment_recorder()
    except KeyboardInterrupt:
        print("\n⛔ Kayıt durduruldu.")
