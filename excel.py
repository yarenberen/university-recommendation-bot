import pandas as pd

# Var olan Excel'i oku
excel_dosya = "yaren.xlsx"
df_existing = pd.read_excel(excel_dosya)

# Yeni verileri hazırla (JSON’dan üniversiteler gibi)
df_json = pd.read_json("okul_net_birlesik.json")
universiteler = df_json["üniversite"].tolist()

# Boş DataFrame oluştur
puan_kolonlari = [
    "Genel Memnuniyet Puanı", 
    "Öğrenim Deneyimin Tatminkarlığı", 
    "Yerleşke ve Yaşamın Doyuruculuğu",
    "Akademik Destek ve İlgi", 
    "Kurum Yönetim ve İşleyişinden Memnuniyet",
    "Öğrenme İmkan ve Kaynaklarının Zenginliği", 
    "Kişisel Gelişim ve Kariyer Desteği"
]

df_new = pd.DataFrame({"Üniversite": universiteler})
for kolon in puan_kolonlari + ["ortalama", "etiket"]:
    df_new[kolon] = ""

# Var olan Excel'in altına ekle
df_combined = pd.concat([df_existing, df_new], ignore_index=True)

# Tekrar Excel’e kaydet
df_combined.to_excel(excel_dosya, index=False)
