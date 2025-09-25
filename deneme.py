import json

# Mevcut veriyi oku
with open("veriler.json", "r", encoding="utf-8") as f:
    veriler = json.load(f)

# Şehir-bölge eşlemesi
sehir_bolge = {
    "İstanbul": "Marmara",
    "Ankara": "İç Anadolu",
    "İzmir": "Ege",
    "Eskişehir": "İç Anadolu",
    "Antalya": "Akdeniz",
    "Kocaeli": "Marmara",
    "Gebze": "Marmara",
    "Bursa": "Marmara",
    "Kayseri": "İç Anadolu",
    "Konya": "İç Anadolu",
    "Gaziantep": "Güneydoğu Anadolu",
    "Kktc": "Akdeniz",
    "Trabzon": "Karadeniz",
    "Siirt": "Güneydoğu Anadolu",
    "Iğdır": "Doğu Anadolu",
    "Ardahan": "Doğu Anadolu",
    "Şırnak": "Güneydoğu Anadolu"
}

# Her veri için bölge ekle
for veri in veriler:
    uni = veri.get("üniversite", "")
    veri["bölge"] = next((bolge for sehir, bolge in sehir_bolge.items() if sehir in uni), "Bilinmiyor")

# Güncellenmiş JSON'u kaydet
with open("veriler_guncel.json", "w", encoding="utf-8") as f:
    json.dump(veriler, f, ensure_ascii=False, indent=4)

print("Bölge kolonlu JSON oluşturuldu: veriler_guncel.json")
