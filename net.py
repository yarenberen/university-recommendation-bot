import requests
from bs4 import BeautifulSoup as bs
import json
import urllib3


# Güvenlik uyarılarını bastır (isteğe bağlı)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# URL ve headers
url = "https://benimkocum.net/bilgisayar-muhendisligi-icin-kac-net-gerekir-2025/?utm_source=chatgpt.com"
headers = {
    "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Safari/605.1.15"
}

# Sayfayı çek
response = requests.get(url, headers=headers, verify=False)
icerik = bs(response.text, 'html.parser')

# Tabloyu bul
table = icerik.find('table', id='benimkocumnet')

if not table:
    print("Tablo bulunamadı.")
    exit()

rows = table.find_all('tr')
veriler = []

# Satırları işle
for row in rows:
    cols = row.find_all('td')
    cols_text = [c.get_text(strip=True) for c in cols]

    if len(cols_text) < 11:
        continue

    veri = {
        "üniversite":cols_text[0],
        "Dip not": cols_text[1],
        "TYT Türkçe": cols_text[3],
        "TYT Sosyal": cols_text[4],
        "TYT Matematik": cols_text[5],
        "TYT Fen": cols_text[6],
        "AYT Mat": cols_text[7],
        "AYT Fizik": cols_text[8],
        "AYT Kimya": cols_text[9],
        "AYT Biyoloji": cols_text[10],
    }

    veriler.append(veri)
    
with open("veriler_guncel2.json", "w", encoding="utf-8") as f:
    json.dump(veriler, f, ensure_ascii=False, indent=4)

print("Veriler başarıyla kaydedildi: veriler_guncel2.json")
