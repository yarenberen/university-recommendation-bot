import pandas as pd

# Excel dosyasını oku
df = pd.read_excel("yaren.xlsx")  # veya df = pd.read_csv("veriler.csv")

# JSON olarak kaydet
df.to_json("okul_net_birlesik.json", orient="records", force_ascii=False)
