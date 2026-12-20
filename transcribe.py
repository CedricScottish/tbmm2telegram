import os
import time
import whisper
from pathlib import Path
import requests

WATCH_DIR = "KAYITLAR"
MODEL_NAME = "medium"
WHISPER_CACHE = Path.home() / ".cache" / "whisper"

TARGET_SIZE = 10 * 1024 * 1024   # 10 MB


# Telegram bot token ve grup chat IDsi
BOT_TOKEN = "xxxxx"
GROUP_CHAT_ID = xxxxx  


def send_to_group(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": GROUP_CHAT_ID, "text": text}
    r = requests.post(url, data=payload)
    if r.status_code == 200:
        print("Mesaj gönderildi ✅")
    else:
        print("Hata:", r.text)


# ===========================
# MODEL KONTROL & YÜKLEME
# ===========================

def load_whisper_offline(model_name):
    WHISPER_CACHE.mkdir(parents=True, exist_ok=True)
    model_file = WHISPER_CACHE / f"{model_name}.pt"

    print("Whisper modeli kontrol ediliyor...")

    if model_file.exists():
        print("[✓] Model lokalde bulundu, internet kullanılmayacak.")
        return whisper.load_model(model_name)

    print("[!] Model bulunamadı, bir kez indirilecek...")
    return whisper.load_model(model_name)

model = load_whisper_offline(MODEL_NAME)

# ===========================
# DOSYA 10 MB OLANA KADAR BEKLE
# ===========================

def wait_until_size_reached(path, target_size):
    """
    Dosya boyutu hedef boyuta (10MB) ulaşana kadar bekler.
    Yazım tamamlandığında transcribe edilir.
    """
    while True:
        try:
            size = os.path.getsize(path)
        except FileNotFoundError:
            time.sleep(0.5)
            continue

        if size >= target_size:
            return

        time.sleep(1)

# ===========================
# TRANSCRIBE
# ===========================

def transcribe_wav(wav_path):
    txt_path = wav_path.replace(".wav", ".txt")

    if os.path.exists(txt_path):
        print(f"[!] Zaten çevrilmiş, atlanıyor: {os.path.basename(txt_path)}")
        return

    print(f"[⏳] Dosya 10 MB olana kadar bekleniyor: {os.path.basename(wav_path)}")
    wait_until_size_reached(wav_path, TARGET_SIZE)

    print(f"[+] Transcribe ediliyor: {os.path.basename(wav_path)}")

    try:
        result = model.transcribe(wav_path, fp16=False)
        text = result["text"].strip()

        with open(txt_path, "w", encoding="utf-8") as f:
            f.write(text)

        print(f"[✓] Yazıldı: {os.path.basename(txt_path)}")
        send_to_group(text)
        

    except Exception as e:
        print(f"[HATA] {wav_path}: {e}")

# ===========================
# KLASÖR İZLEME
# ===========================

def watch_folder():
    print("\n▶ Klasör izleme başladı:", WATCH_DIR, "\n")
    already_seen = set()

    while True:
        wav_files = [f for f in os.listdir(WATCH_DIR) if f.lower().endswith(".wav")]

        for wav_file in wav_files:
            full_path = os.path.join(WATCH_DIR, wav_file)

            if full_path not in already_seen:
                already_seen.add(full_path)
                transcribe_wav(full_path)

        time.sleep(1)

# ===========================
# MAIN
# ===========================

if __name__ == "__main__":
    try:
        watch_folder()
    except KeyboardInterrupt:
        print("\n⛔ Durduruldu.")
