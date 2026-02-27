import pandas as pd
import numpy as np


data ={

    "Urun": ["Laptop", "Mouse", "Monitör", "Klavye", "Laptop", "Mouse", "Klavye", "Monitör", "Laptop", "Mouse"],
    "Kategori": ["Elektronik", "Aksesuar", "Elektronik", "Aksesuar", "Elektronik", "Aksesuar", "Aksesuar", "Elektronik", "Elektronik", "Aksesuar"],
    "Satis_Adedi": [10, 50, 20, 35, 12, 55, 40, 18, 15, 60],
    "Birim_Fiyat": [15000, 500, 4500, 1200, 16000, 450, 1100, 4600, 15500, 480],
    "Sube": ["Istanbul", "Ankara", "Izmir", "Istanbul", "Ankara", "Izmir", "Istanbul", "Ankara", "Izmir", "Istanbul"]
}



df = pd.DataFrame(data) #toblolastırıyo
df["Toplam_Ciro"] = df["Satis_Adedi"] * df["Birim_Fiyat"]
df ["indirim_tutari"] =np.where(df["Satis_Adedi"]>40,df["Toplam_Ciro"]*0.1,0)#burada sart var satıs adedi  40 tan buyukse  toplam citonun onda birini hesaaplayım indirim tutarı yazar
df["Net_kazanc"] = df ["Toplam_Ciro"] - df["indirim_tutari"]
kategori_analizi =df.groupby("Kategori")["Net_kazanc"].agg(["sum","mean","count"])
#yukarıdakı satırı acıklıyorum   kategori sutununa bakar aynı isimdeki satırları bir araya toplar ve sadece elektronik ve aksesurları 2 ayrı parca yapar
#sonra sadece net kazancı ele alır hesaplama icin 
#sum: Git o gruptaki sayıları topla.,mean: Git o gruptaki sayıların ortalamasını alır ,count: O grupta kaç tane satır olduğunu say.agg (aggregate - toplulaştırma) fonksiyonunun içine bir liste ["sum", "mean", "count"] olarak gönderiyorsun.
ozel_satislar = df[(df["Sube"]== "Istanbul")&(df["Net_kazanc"]>2000)]
# Bilgisayarındaki bir dosyayı okumak

#df = pd.read_csv("satis_verileri.csv") 
# Veya bir Excel dosyasını okumak
#df = pd.read_excel("rapor.xlsx") 
#url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
#df = pd.read_csv(url)
# Veya bir Excel dosyasını okumak
# Windows'ta adres yazarken başına 'r' koymayı unutma (raw string demek)
df = pd.read_excel(r"C:\Users\HP\Desktop\ömer said\Kitap1.xlsx")
# 1. Maaşı 50.000'den fazla olanları filtrele
zenginler = df[df["Maas"] > 50000]

# 2. Departman bazlı ortalama maaşları bul (Az önce öğrendiğimiz groupby!)
dept_maas = df.groupby("Departman")["Maas"].mean()

# 3. Yeni bir sütun ekle: "Satis_Verimi" (Satis_Adedi / Deneyim_Yili)
df["Satis_Verimi"] = df["Satis_Adedi"] / df["Deneyim_Yili"]

print(df)
print("\nDepartman Ortalamaları:")
print(dept_maas)
print("         TÜM TABLO       ")
print(df)
print("\n          KATEGORİK BAZLI ÖZET        ")
print(kategori_analizi)
print("\n         istambul için    ")
print(ozel_satislar)
