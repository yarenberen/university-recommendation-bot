import pandas as pd
import mysql.connector
import os
from dotenv import load_dotenv
load_dotenv()

# Excel dosyasını oku
df = pd.read_excel("yaren.xlsx")

# MySQL bağlantısı
connection = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)
cursor = connection.cursor()

# Kolon isimlerini backtick ile sar ve tipleri TEXT yap
kolonlar = ", ".join([f"`{col}` TEXT" for col in df.columns])

# Tabloyu oluştur
cursor.execute(f"CREATE TABLE IF NOT EXISTS memnuniyet ({kolonlar})")

# Verileri ekle
for i, row in df.iterrows():
    placeholders = ", ".join(["%s"] * len(row))
    columns = ", ".join([f"`{col}`" for col in df.columns])
    sql = f"INSERT INTO memnuniyet ({columns}) VALUES ({placeholders})"
    cursor.execute(sql, tuple(row))

connection.commit()
cursor.close()
connection.close()

print("Excel verileri 'memnuniyet' tablosuna eklendi!")
