import requests
from bs4 import BeautifulSoup as bs
import json

url = 'https://www.osymli.com/universite/taban-puanlari/bilgisayar-muhendisligi-taban-puanlari-ve-basari-siralamalari.html?utm_source=chatgpt.com'
headers = {
    "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Safari/605.1.15"
}

response = requests.get(url, headers=headers)
icerik = bs(response.text, 'html.parser')

table = icerik.find('table', id='tablepress-330')
rows = table.find_all('tr')
veriler=[]

for row in rows:
    cols = row.find_all('td')
    cols_text = [c.get_text(strip=True) for c in cols]

    veri = {
        "üniversite": cols_text[0] if len(cols_text) > 0 else "Bilinmiyor",
        "program": cols_text[1] if len(cols_text) > 1 else "Bilinmiyor",
        "yerleşen_türü": cols_text[2] if len(cols_text) > 2 else "Bilinmiyor",
        "kontenjan": int(cols_text[3].replace(".", "")) if len(cols_text) > 3 and cols_text[3] else 0,
        "taban_puan": float(cols_text[4].replace(",", ".")) if len(cols_text) > 4 and cols_text[4] else 0.0,
        "başarı_sırası": int(cols_text[5].replace(".", "").replace(",", "")) if len(cols_text) > 5 and cols_text[5] else 0
    }

    veriler.append(veri)


with open("veriler.json", "w", encoding="utf-8") as f:
    json.dump(veriler, f, ensure_ascii=False, indent=4)

print("JSON dosyası oluşturuldu: veriler.json")

    