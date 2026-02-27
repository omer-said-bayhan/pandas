import pandas as pd
import numpy as np

satislar = np.random.randint(100,1000,5)

data ={
"Gün": ["Pzts", "Salı", "Çar", "Per", "Cuma"],#burada bi zsözlüğümü oluşturuyoruz buradsa aynı sayıda olmak zorundaymıs
    "Ciro": satislar,
    "Personel_Sayisi": [3, 4, 3, 5, 2]
}

df = pd.DataFrame(data)# burada bize tabloya dönüştürüyo 
df["Verimli"] = df["Ciro"] / df["Personel_Sayisi"]
zengin_gunler = df[df["Ciro"]> 700] #burada 700 den buyuk olan günker zengin gun olarak niteliyoruz
ozel_gunler = df[(df["Ciro"]> 700)& (df["Personel_Sayisi"]==3)]
verimli_gunler = df[(df["Verimli"]>700)& (df["Personel_Sayisi"]<3)]
ozet = df.groupby("Personel_Sayisi")["Ciro"].mean()
df["Log_Ciro"] = np.log(df["Ciro"])# basit anlamda küçültüyo
print(ozet)
print(verimli_gunler)
print(zengin_gunler)
print(ozel_gunler)
print(df.head(5))