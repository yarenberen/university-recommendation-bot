import json

with open("veriler.json", "r", encoding="utf-8") as f:
    veriler = json.load(f)
print("Merhaba genç üniversiteli! Sana yardımcı olabilmem için lütfen")
puan = float(input("Puanınızı girin: "))
sıra = int(input("Sıralamanızı girin: "))

kazanim = []
riskli = []

for veri in veriler:
    try:
        taban_puan = float(veri["taban_puan"].replace(",", "."))
        basari_sirasi = int(veri["başarı_sırası"].replace(".", ""))
    except:
        continue

    # Kesin kazanabilen
    if puan >= taban_puan and sıra <= basari_sirasi:
        kazanim.append(veri)
    # Riskli okullar
    elif (puan >= taban_puan - 50 and puan < taban_puan) or (sıra <= basari_sirasi + 1000 and sıra > basari_sirasi):
        riskli.append(veri)


kazanim_sinirli = kazanim[:24]
riskli_sinirli = riskli[:5]


print("\n Senin için seçtiğim okullar (max 24):")
for okul in kazanim_sinirli:
    print(f"{okul['üniversite']} - {okul['program']} | Taban Puan: {okul['taban_puan']} | Başarı Sırası: {okul['başarı_sırası']}")

print("\n!! Riskli okullar (max 5):")
for okul in riskli_sinirli:
    print(f"{okul['üniversite']} - {okul['program']} | Taban Puan: {okul['taban_puan']} | Başarı Sırası: {okul['başarı_sırası']}")


see_all = input("\nBunlar benim senin için seçtiğim okullar. Tüm okulları görmek istiyorsan 'evet', istemiyorsan 'hayır' yazabilirsin: ").lower()

if see_all == "evet":
    print("\nTüm kazanabileceğiniz okullar:")
    for okul in kazanim:
        print(f"{okul['üniversite']} - {okul['program']} | Taban Puan: {okul['taban_puan']} | Başarı Sırası: {okul['başarı_sırası']}")
    
    print("\n!!Tüm riskli okullar:")
    for okul in riskli:
        print(f"{okul['üniversite']} - {okul['program']} | Taban Puan: {okul['taban_puan']} | Başarı Sırası: {okul['başarı_sırası']}")

if see_all =="hayır":
    print("Beni tercih ettiğin için teşekkürler!Görüşmek üzere...")