import mysql.connector
import json
import sys
import unidecode
import os
from dotenv import load_dotenv
load_dotenv()

# JSON dosyası
json_dosya = "okul_net_birlesik.json"

# Veritabanı bilgileri
db_config = {
    "host": os.getenv("DB_HOST"),
    "user": os.getenv("DB_USER"),        # MySQL kullanıcı adı
    "password": os.getenv("DB_PASSWORD"), # MySQL şifresi
    "database": os.getenv("DB_NAME")     # Veritabanı adı
}

# Tablo adı
tablo_adi = "tablo_adi"

# JSON verisini oku
try:
    with open(json_dosya, "r", encoding="utf-8") as f:
        veriler = json.load(f)
except FileNotFoundError:
    print(f"Hata: '{json_dosya}' dosyası bulunamadı.")
    sys.exit(1)

if not veriler:
    print("JSON dosyası boş!")
    sys.exit(1)

# Kolon isimlerini normalize et
def normalize_kolon(kolon):
    kolon = unidecode.unidecode(kolon)  # Türkçe karakterleri dönüştür
    kolon = kolon.replace(" ", "_")     # Boşlukları alt çizgi ile değiştir
    return kolon

# Tüm veriler için kolon isimlerini normalize et
veriler_normal = []
for veri in veriler:
    veri_norm = {normalize_kolon(k): v for k, v in veri.items()}
    veriler_normal.append(veri_norm)

connection = None
try:
    connection = mysql.connector.connect(**db_config)
    cursor = connection.cursor()

    # Eğer tablo varsa sil
    cursor.execute(f"DROP TABLE IF EXISTS `{tablo_adi}`")

    # Tabloyu oluştur
    kolonlar = veriler_normal[0].keys()
    kolon_tanimi = []
    for kolon in kolonlar:
        deger = veriler_normal[0][kolon]
        if isinstance(deger, int):
            kolon_tanimi.append(f"`{kolon}` INT")
        elif isinstance(deger, float):
            kolon_tanimi.append(f"`{kolon}` FLOAT")
        else:
            kolon_tanimi.append(f"`{kolon}` VARCHAR(255)")

    create_table_sql = f"CREATE TABLE `{tablo_adi}` ({', '.join(kolon_tanimi)})"
    cursor.execute(create_table_sql)

    # Verileri ekle
    toplam = 0
    for veri in veriler_normal:
        kolonlar_backtick = ", ".join([f"`{k}`" for k in veri.keys()])
        yer_tutucular = ", ".join(["%s"] * len(veri))
        degerler = tuple(veri.values())
        insert_sql = f"INSERT INTO `{tablo_adi}` ({kolonlar_backtick}) VALUES ({yer_tutucular})"
        cursor.execute(insert_sql, degerler)
        toplam += 1

    connection.commit()
    print(f"{toplam} satır eklendi.")

except mysql.connector.Error as e:
    print("MySQL Hatası:", e)

finally:
    if connection and connection.is_connected():
        cursor.close()
        connection.close()
        print("Bağlantı kapatıldı")
