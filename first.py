import requests
from bs4 import BeautifulSoup as bs
import json

url = 'https://universitetercihrobotu.com/bilgisayar-muhendisligi-taban-puanlari-ve-basari-siralamalari-36'
response = requests.get(url, headers={"user-agent": "Mozilla/5.0"})
soup = bs(response.text, 'html.parser')

rows = soup.select('table tr')  # Tabloya uyarlayarak seç
veriler = []
for row in rows[1:]:  # Başlık satırını atla
    cols = row.find_all('td')
    if len(cols) < 5:
        continue
    uni = cols[0].text.strip()
    program = cols[1].text.strip()
    kontenjan = cols[3].text.strip()
    puan = cols[4].text.strip()
    sıra = cols[5].text.strip()
    ucret = cols[6].text.strip() if len(cols) > 6 and cols[6].text.strip() != "" else "Bilinmiyor"


    veriler.append({
        "üniversite": uni,
        "program": program,
        "kontenjan": kontenjan,
        "taban_puan": puan,
        "başarı_sırası": sıra,
        "ücret":ucret
    })

with open("tum_veriler.json", "w", encoding="utf-8") as f:
    json.dump(veriler, f, ensure_ascii=False, indent=2)

print(f"{len(veriler)} kayıt çekildi ve JSON’a kaydedildi.")
