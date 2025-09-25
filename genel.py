import pandas as pd
import mysql.connector
import json
import unidecode
import sys
import os
from dotenv import load_dotenv
load_dotenv()

# Dosya ve veritabanı ayarları
excel_dosya = "yaren.xlsx"
json_dosya = "okul_net_birlesik.json"

db_config = {
    "host": os.getenv("DB_HOST"),
    "user": os.getenv("DB_USER"),        # MySQL kullanıcı adı
    "password": os.getenv("DB_PASSWORD"), # MySQL şifresi
    "database": os.getenv("DB_NAME")     # Veritabanı adı
}

tablo_adi = "tablo_adi"

# 1️⃣ Excel dosyasını oku (tüm hücreleri string olarak)
df = pd.read_excel(excel_dosya, dtype=str)

# 2️⃣ Tüm boş hücreleri boş string yap
df.fillna("", inplace=True)

# 3️⃣ Boşlukları ve özel karakterleri temizle (opsiyonel)
df = df.applymap(lambda x: x.strip() if isinstance(x, str) else x)

# 4️⃣ JSON'a kaydet (opsiyonel, kontrol için)
df.to_json(json_dosya, orient="records", force_ascii=False, indent=4)

# 5️⃣ Kolon isimlerini normalize et
def normalize_kolon(kolon):
    kolon = unidecode.unidecode(kolon)  # Türkçe karakterleri dönüştür
    kolon = kolon.replace(" ", "_")     # Boşlukları alt çizgi yap
    return kolon

veriler_normal = []
for veri in df.to_dict(orient="records"):
    veri_norm = {normalize_kolon(k): v for k, v in veri.items()}
    veriler_normal.append(veri_norm)

# 6️⃣ MySQL bağlantısı ve tablo işlemleri
connection = None
try:
    connection = mysql.connector.connect(**db_config)
    cursor = connection.cursor()

    # Tablo yoksa oluştur
    kolonlar_ilk = veriler_normal[0].keys()
    kolon_tanimi = []
    for kolon in kolonlar_ilk:
        deger = veriler_normal[0][kolon]
        # Tüm hücreler string olduğu için VARCHAR(255) kullanıyoruz
        kolon_tanimi.append(f"`{kolon}` VARCHAR(255)")

    create_table_sql = f"CREATE TABLE IF NOT EXISTS `{tablo_adi}` ({', '.join(kolon_tanimi)})"
    cursor.execute(create_table_sql)

    # Eksik kolonları ekle
    for veri in veriler_normal:
        for kolon in veri.keys():
            cursor.execute(f"SHOW COLUMNS FROM `{tablo_adi}` LIKE '{kolon}'")
            if cursor.fetchone() is None:
                cursor.execute(f"ALTER TABLE `{tablo_adi}` ADD COLUMN `{kolon}` VARCHAR(255)")

    # Verileri tabloya ekle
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
