import json

with open("okul_net_birlesik.json", "r", encoding="utf-8") as f:
    veriler = json.load(f)
    print(len(veriler)) 