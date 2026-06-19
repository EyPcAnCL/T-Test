import numpy as np
import pandas as pd
from scipy import stats

veriler = pd.Series(np.random.randint(1, 100, size=30))
test_degeri = np.random.randint(40, 60)  # Test edilecek değer

t_istatistik, p_deger = stats.ttest_1samp(veriler, test_degeri)

print("=" * 48)
print("📌 TEK ÖRNEKLEM T-TESTİ")
print("=" * 48)
print(f"Veriler (ilk 10)    : {veriler[:10].tolist()}")
print(f"Örneklem Ortalaması : {veriler.mean():.2f}")
print(f"Test Değeri         : {test_degeri}")
print("-" * 48)
print(f"T İstatistiği       : {t_istatistik:.4f}")
print(f"P Değeri            : {p_deger:.4f}")
print("-" * 48)
if p_deger < 0.05:
    print("✅ H0 REDDEDİLDİ! Ortalama test değerinden farklı.")
else:
    print("❌ H0 KABUL EDİLDİ! Ortalama test değerine eşit sayılır.")
print("=" * 48)
