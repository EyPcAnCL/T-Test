import numpy as np
import pandas as pd
from scipy import stats

# Örnek: Bir eğitim öncesi ve sonrası test skorları
once  = pd.Series(np.random.randint(40, 70, size=20))
sonra = once + np.random.randint(-5, 20, size=20)  # Genelde artış var

t_istatistik, p_deger = stats.ttest_rel(once, sonra)

print("=" * 48)
print("📌 BAĞIMLI İKİ ÖRNEKLEM T-TESTİ (Paired)")
print("=" * 48)
print(f"Öncesi Ortalaması   : {once.mean():.2f}")
print(f"Sonrası Ortalaması  : {sonra.mean():.2f}")
print(f"Ortalama Fark       : {(sonra - once).mean():.2f}")
print("-" * 48)
print(f"T İstatistiği       : {t_istatistik:.4f}")
print(f"P Değeri            : {p_deger:.4f}")
print("-" * 48)
if p_deger < 0.05:
    print("✅ H0 REDDEDİLDİ! Eğitim anlamlı bir fark yarattı.")
else:
    print("❌ H0 KABUL EDİLDİ! Anlamlı bir fark gözlemlenmedi.")
print("=" * 48)
