import json
import re

# --- 1. Sadece eşleşme için normalize ---
def normalize(text):
    if not text:
        return ""
    # Küçük harfe çevir, noktalama ve parantezleri kaldır
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    text = " ".join(text.split())
    return text.strip()

# --- 2. Kontenjan stringini integer yap ---
def kontenjan_to_int(kontenjan):
    if not kontenjan:
        return 0
    if '+' in kontenjan:
        try:
            return sum(int(x) for x in kontenjan.split('+'))
        except:
            return 0
    try:
        return int(kontenjan)
    except:
        return 0

# --- 3. Anahtar oluşturma (sadece normalize edilmiş üniversite + kontenjan) ---
def key_for_matching(veri):
    uni = normalize(veri.get("üniversite", ""))
    kont = kontenjan_to_int(veri.get("kontenjan", "0"))
    return f"{uni} {kont}", uni

# --- 4. JSON verilerini yükle ---
with open("veriler_guncel2.json", "r", encoding="utf-8") as f:
    net_verileri = json.load(f)

with open("tum_veriler.json", "r", encoding="utf-8") as f:
    okul_bilgileri = json.load(f)

# --- 5. Net verilerini sözlük haline getir ---
net_dict_full = {}
net_dict_uni = {}

for veri in net_verileri:
    key_full, key_uni = key_for_matching(veri)
    net_dict_full[key_full] = veri
    net_dict_uni[key_uni] = veri

# --- 6. Eşleştirme ve birleştirme ---
birlesik_liste = []
for okul in okul_bilgileri:
    key_full, key_uni = key_for_matching(okul)

    net_veri = None
    if key_full in net_dict_full:
        net_veri = net_dict_full[key_full]
        print(f"✅ Tam eşleşti: {okul['üniversite']} ({okul['kontenjan']})")
    elif key_uni in net_dict_uni:
        net_veri = net_dict_uni[key_uni]
        print(f"⚠️ Sadece üniversite eşleşti: {okul['üniversite']}")
    else:
        print(f"❌ Hiç eşleşmedi: {okul['üniversite']} ({okul['kontenjan']})")

    if net_veri:
        net_veri_filtered = {
            f"net_{k}": v
            for k, v in net_veri.items()
            if k not in ["üniversite", "program", "kontenjan", "Dip not"]
        }
        birlesik = {**okul, **net_veri_filtered}
    else:
        birlesik = okul

    birlesik_liste.append(birlesik)

# --- 7. Sonucu kaydet ---
with open("okul_net_birlesik.json", "w", encoding="utf-8") as f:
    json.dump(birlesik_liste, f, ensure_ascii=False, indent=4)

print(f"{len(birlesik_liste)} okul işlendi. ✅ Burs ve İngilizce ifadeleri korundu.")
