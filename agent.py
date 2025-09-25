# region work_ollama_universite_mysql_v2

import mysql.connector
import re
from ollama import chat
from dotenv import load_dotenv
import os

# ------------------------
# 1️⃣ Veritabanı Bağlantısı
# ------------------------
load_dotenv()
def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

# ------------------------
# 2️⃣ Sorgular
# ------------------------
def okul_getir_puan(puan: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT u.`universite`, u.`taban_puan`, u.`basari_sirasi`, u.`ucret`, d.`Genel Memnuniyet Puanı`
        FROM `tablo_adi` u
        JOIN `memnuniyet` d ON u.`universite` = d.`Üniversite`
        WHERE u.`taban_puan` <= %s
        ORDER BY u.`taban_puan` DESC
        LIMIT 5
    """, (puan,))
    rows = cur.fetchall()
    conn.close()
    return rows

def okul_getir_sira(sira: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT u.`universite`, u.`taban_puan`, u.`basari_sirasi`, u.`ucret`, d.`Genel Memnuniyet Puanı`
        FROM `tablo_adi` u
        JOIN `memnuniyet` d ON u.`universite` = d.`Üniversite`
        WHERE u.`basari_sirasi` >= %s
        ORDER BY u.`basari_sirasi` ASC
        LIMIT 5
    """, (sira,))
    rows = cur.fetchall()
    conn.close()
    return rows

# ------------------------
# 3️⃣ Guardrail: Konu kontrol
# ------------------------
def guardrail_kontrol(soru: str):
    keywords = ["puan", "başarı sira", "başarı sıram", "sira", "sıra", "memnuniyet", "ucret", "ücret", "universite", "üniversite", "okul", "tercih"]
    return any(word in soru.lower() for word in keywords)


# ------------------------
# 4️⃣ Triage: Hangi kriter
# ------------------------
def parse_input(soru: str):
    match = re.search(r"\b(\d{2,3})\b", soru)  # puan
    if match:
        return "puan", int(match.group(1))
    match2 = re.search(r"\b(\d{3,6})\b", soru)  # başarı sırası
    if match2:
        return "sira", int(match2.group(1))
    return None, None

# ------------------------
# 5️⃣ Ollama prompt oluştur
# ------------------------
def generate_prompt(soru: str, kriter: str, deger: int, veriler):
    return [
        {"role": "system", "content": "You are a university advisor AI."},
        {"role": "user", "content": f"""
User's question: {soru}
Criteria: {kriter if kriter else 'yok'}
Value: {deger if deger else 'yok'}
Database results: {veriler}

Instructions:
- Explain clearly which universities the student can apply to based on the criteria.
- Use simple, understandable language.
- Highlight the most suitable options.
"""}
    ]

# ------------------------
# 6️⃣ Main
# ------------------------
def main():
    sorular = [
        "Benim puanım 480, hangi üniversitelere girebilirim?",
        "Başarı sıram 50000, hangi devlet üniversiteleri çıkar?",
        
    ]

    for soru in sorular:
        if not guardrail_kontrol(soru):
            print(f"Soru guardrail'den geçemedi: '{soru}'\n--------------------------------------------------")
            continue

        kriter, deger = parse_input(soru)

        if kriter == "puan":
            veriler = okul_getir_puan(deger)
        elif kriter == "sira":
            veriler = okul_getir_sira(deger)
        else:
            veriler = []

        prompt_messages = generate_prompt(soru, kriter, deger, veriler)
        cevap = chat(model="gpt-oss:20b", messages=prompt_messages)
        print(f"Soru: {soru}\nCevap:\n{cevap}\n--------------------------------------------------")

if __name__ == "__main__":
    main()

# endregion work_ollama_universite_mysql_v2
