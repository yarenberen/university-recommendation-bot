import pandas as pd
import joblib
import sqlalchemy
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
import seaborn as sns
import matplotlib.pyplot as plt

# 1️⃣ MySQL bağlantısı
engine = sqlalchemy.create_engine("mysql+mysqlconnector://root:yaren03hatun*@localhost:3306/demo")

# 2️⃣ Veriyi JOIN ile çek
"""query = 
soru: lütfen başarı sıranı vyea puıanu gir 
selecet from where baassr sirası : 20 büyük olanları  ve küük getyir.
elimizde bir tane dafaram olacak 

1. kural bu okullar belrili bir sıraısnı verecek  bu başarı sıraısna göre ortalam degerleri alıncak modelie sıraısyla göndeirlecke
kulalnıc  göercei format
okul adı      sırası     puan     etiketi(okulun durumu)
etü           150.000    250      1
yu            130.000    280      1                           ogr puanı:251     basarı sırası:   140.000
kt            450.000    100      0

- agent ne diyecek karar vercek bu başrısna ve senin puana göre en iyi seçenek ve kaznama ihtimlin 
   senin puanın göre etü ve kt yerleşeb,ilirsin fakat etü çok iyi olduğu tercih sıranda 1 sıra olsun yu univeristesi yu univeriste gelmesi biraz zor 
okul adı      sırası     puan     etiketi(okulun durumu)
etü           150.000    250      iyi   (5*)
yu            130.000    280      iyi   (5*)                            ogr puanı:251     basarı sırası:   140.000
kt            450.000    100      kötü  (3*)
"""


# 1️⃣ Veri tabanında verileri alma modeli yükle

model = joblib.load("model.pkl")


# 1️⃣ Veri tabanında aldık

puan_input = input("Puan girin (boş bırakabilirsiniz): ")
sira_input = input("Başarı sırasını girin (boş bırakabilirsiniz): ")


puan_alt = puan_ust = None
sira_alt = sira_ust = None

if puan_input.strip() != "":
    puan = float(puan_input)
    puan_alt = puan - 30
    puan_ust = puan + 30

if sira_input.strip() != "":
    sira = float(sira_input)
    sira_alt = sira - 30
    sira_ust = sira + 30

# 4️⃣ SQL sorgusunu dinamik oluştur
conditions = []
if puan_alt is not None:
    conditions.append(f"(t.taban_puan BETWEEN {puan_alt} AND {puan_ust})")
if sira_alt is not None:
    conditions.append(f"(t.basari_sirasi BETWEEN {sira_alt} AND {sira_ust})")

if conditions:
    where_clause = "WHERE " + " OR ".join(conditions)
else:
    where_clause = ""  # Hiçbir filtre yoksa tüm tablo gelir

query = f"""
SELECT *
FROM demo.yeni_tablo t
INNER JOIN demo.yeni_mem m
    ON t.universite = m.`Üniversite`
{where_clause}
ORDER BY t.basari_sirasi ASC;
"""

# 5️⃣ Veriyi çek
df = pd.read_sql(query, engine)
print("✅ Veriler çekildi. Boyut:", df.shape)
print(df)


# 1️⃣ ortalama kolonu oluşturma işlemi

# Ortalama almak istediğin kolonlar
kolonlar = [
    "Genel Memnuniyet Puanı",
    "Öğrenim Deneyimin Tatminkarlığı",
    "Yerleşke ve Yaşamın Doyuruculuğu",
    "Akademik Destek ve İlgi",
    "Kurumun Yönetim ve İşleyişinden Memnuniyet",
    "Öğrenme İmkan ve Kaynaklarının Zenginliği",
    "Kişisel Gelişim ve Kariyer Desteği"
]
for col in kolonlar:
    df[col] = pd.to_numeric(df[col], errors='coerce')

df['ortalama'] = df[kolonlar].mean(axis=1)
print(df.head())


# 1️⃣ Veri tabanında aldığımız listedeki okulların ortalama kolon bilgisini alıp mmodel ver etiketiniğ atasın

X = df[['ortalama']]
df['tahmin'] = model.predict(X)
print("\n Tahmin edilenetiket", df[['universite','ortalama','tahmin']])
