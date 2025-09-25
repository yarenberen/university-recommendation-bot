import pandas as pd
import joblib
import sqlalchemy
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
import seaborn as sns
import matplotlib.pyplot as plt

from dotenv import load_dotenv
import os
from sqlalchemy import create_engine


load_dotenv()


db_user = os.getenv("DB_USER")
db_password = os.getenv("DB_PASSWORD")
db_host = os.getenv("DB_HOST")
db_port = os.getenv("DB_PORT")
db_name = os.getenv("DB_NAME")


engine = create_engine(f"mysql+mysqlconnector://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}")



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
