import pandas as pd

# Dosya yolları
csv_yolu = "/Users/yarenberenozturk/Downloads/data.csv"
excel_dosya = "/Users/yarenberenozturk/Desktop/openai/yaren.xlsx"

# CSV ve Excel dosyalarını oku
df_tuma = pd.read_csv(csv_yolu)
df_existing = pd.read_excel(excel_dosya, engine="openpyxl")

# Üniversite isimlerini normalize et
df_existing['Üniversite_norm'] = df_existing['Üniversite'].str.strip().str.lower()
df_tuma['Üniversite_norm'] = df_tuma['Üniversite'].str.strip().str.lower()

# Puan kolonları
puan_kolonlari = [
    "Genel Memnuniyet Puanı",
    "Öğrenim Deneyimin Tatminkarlığı",
    "Yerleşke ve Yaşamın Doyuruculuğu",
    "Akademik Destek ve İlgi",
    "Kurumun Yönetim ve İşleyişinden Memnuniyet",
    "Öğrenme İmkan ve Kaynaklarının Zenginliği",
    "Kişisel Gelişim ve Kariyer Desteği"
]

# CSV’den verileri Excel’e ekle
for kolon in puan_kolonlari:
    if kolon in df_tuma.columns:
        df_existing = df_existing.merge(
            df_tuma[['Üniversite_norm', kolon]],
            on='Üniversite_norm',
            how='left',
            suffixes=('', '_csv')
        )
        df_existing[kolon] = df_existing[f"{kolon}_csv"].combine_first(df_existing[kolon])
        df_existing.drop(columns=[f"{kolon}_csv"], inplace=True)

# Ortalama ve etiket hesapla
df_existing['ortalama'] = df_existing[puan_kolonlari].mean(axis=1)

def etiketle(row):
    val = row['değer'] if 'değer' in row else row['ortalama']
    if val > row['ortalama']:
        return "kötü"
    elif val == row['ortalama']:
        return "çok iyi"
    else:
        return "iyi"

df_existing['etiket'] = df_existing.apply(etiketle, axis=1)

# Mevcut Excel dosyasının üzerine yaz
df_existing.to_excel(excel_dosya, index=False, engine="openpyxl")

print(f"İşlem tamamlandı! Eski dosya güncellendi: {excel_dosya}")
