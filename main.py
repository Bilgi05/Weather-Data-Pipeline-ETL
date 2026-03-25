import requests
import pandas as pd
import sqlite3
from datetime import datetime
import os

# --- AYARLAR ---
API_KEY = "a38bd4b78f26ea6f0b2f3cbf0cc2f455"
CITY = "Kayseri" 
URL = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

def run_pipeline():
    # 1. ADIM: VERİYİ ÇEK (EXTRACT)
    print(f"--- {datetime.now()} Sefer Başladı ---")
    response = requests.get(URL)
    
    if response.status_code == 200:
        data = response.json()
        
        # 2. ADIM: VERİYİ TEMİZLE VE DÜZENLE (TRANSFORM)
        islenmis_veri = {
            "Sehir": data["name"],
            "Sicaklik": data["main"]["temp"],
            "Nem": data["main"]["humidity"],
            "Durum": data["weather"][0]["description"],
            "Ruzgar_Hizi": data["wind"]["speed"],
            "Kayit_Tarihi": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        df = pd.DataFrame([islenmis_veri])
        print("Veri başarıyla işlendi.")

        # 3. ADIM: VERİYİ SAKLA (LOAD)
        # SQLite Veritabanına kaydet
        conn = sqlite3.connect("hava_durumu_arsivi.db")
        df.to_sql("kayitlar", conn, if_exists="append", index=False)
        conn.close()
        
        # Yedek olarak CSV dosyasına da yaz
        csv_path = "hava_durumu.csv"
        df.to_csv(csv_path, mode='a', header=not os.path.exists(csv_path), index=False)
        
        print("Veri veritabanına ve CSV dosyasına başarıyla kaydedildi.\n")
    else:
        print("Hata: API'den veri çekilemedi. Anahtarınızı kontrol edin.")

if __name__ == "__main__":
    run_pipeline()