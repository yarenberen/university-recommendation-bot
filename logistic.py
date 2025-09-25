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
query = """
SELECT 
    m.ortalama,
    m.etiket
FROM demo.tablo_adi t
INNER JOIN demo.memnuniyet m
    ON t.universite = m.`Üniversite`;
"""
df = pd.read_sql(query, engine)
print("✅ Veri başarıyla çekildi. Boyut:", df.shape)



X = df[['ortalama']]
y = df['etiket']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LogisticRegression()
model.fit(X_train,y_train) # model eğtiiyioruz


# tahmin fonk.
y_pred = model.predict(X_test)


print(classification_report(y_test,y_pred))

# modeli kaydet

joblib.dump(model,"model.pkl")
print("Modeli kaydetme başarılı")