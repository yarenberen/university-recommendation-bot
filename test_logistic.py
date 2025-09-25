# test_logistic.py
import pytest

# Ana koddan değişkenleri import et
from logistic import df, X_train, X_test, y_train, y_test, y

def test_dataframe_not_empty():
    """Veri çekildi mi, boş değil mi?"""
    assert not df.empty, "❌ Veri çerçevesi boş!"

def test_numeric_columns():
    """Sayısal kolonlarda NaN kalmadı mı?"""
    numeric_cols = [
        "kontenjan","taban_puan","basari_sirasi","ucret",
        "net_TYT_Turkce","net_TYT_Sosyal","net_TYT_Matematik","net_TYT_Fen",
        "net_AYT_Mat","net_AYT_Fizik","net_AYT_Kimya","net_AYT_Biyoloji",
        "Genel Memnuniyet Puanı","Öğrenim Deneyimin Tatminkarlığı",
        "Yerleşke ve Yaşamın Doyuruculuğu","Akademik Destek ve İlgi",
        "Kurumun Yönetim ve İşleyişinden Memnuniyet",
        "Öğrenme İmkan ve Kaynaklarının Zenginliği",
        "Kişisel Gelişim ve Kariyer Desteği","ortalama","değer"
    ]
    for col in numeric_cols:
        assert df[col].notna().all(), f"❌ {col} kolonunda NaN var!"

def test_target_values():
    """Etiketler doğru tipte mi ve 0/1 değerlerini içeriyor mu?"""
    assert set(y.unique()).issubset({0,1}), "❌ Etiketler 0/1 dışında değer içeriyor!"

def test_model_training():
    """Model fit edilebiliyor mu ve tahmin yapabiliyor mu?"""
    from sklearn.linear_model import LogisticRegression
    model = LogisticRegression(max_iter=1000)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    assert len(y_pred) == len(y_test), "❌ Tahmin uzunluğu test seti ile eşleşmiyor!"
