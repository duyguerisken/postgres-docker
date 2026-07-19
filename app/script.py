import os
import time
import psycopg2

print("Python betiği başlatıldı. Veri tabanına bağlanılıyor...")

# Veri tabanının ayağa kalkması için 5 saniye bekleyelim
time.sleep(5)

try:
    # Docker Compose'da tanımlayacağımız değişkenlerle bağlantı kuruyoruz
    connection = psycopg2.connect(
        host="db",  # Docker Compose içindeki servis adı
        database=os.environ.get("POSTGRES_DB", "TEST_DB"),
        user=os.environ.get("POSTGRES_USER", "duygu"),
        password=os.environ.get("POSTGRES_PASSWORD", "sifre123"),
        port="5432"
    )
    
    cursor = connection.cursor()
    
    # Python üzerinden yeni bir veri ekleyelim
    print("Python üzerinden yeni veri ekleniyor...")
    cursor.execute(
        "INSERT INTO kullanicilar (isim, rol) VALUES (%s, %s);",
        ("Gemini-Docker-Bot", "Asistan")
    )
    connection.commit()
    
    # Güncel tabloyu çekip ekrana basalım
    cursor.execute("SELECT * FROM kullanicilar;")
    rows = cursor.fetchall()
    
    print("\n--- GÜNCEL KULLANICI LİSTESİ ---")
    for row in rows:
        print(f"ID: {row[0]} | İsim: {row[1]} | Rol: {row[2]}")
    print("--------------------------------\n")
    
    cursor.close()
    connection.close()
    print("İşlem başarıyla tamamlandı, bağlantı kapatıldı.")

except Exception as error:
    print(f"Veri tabanına bağlanırken hata oluştu: {error}")