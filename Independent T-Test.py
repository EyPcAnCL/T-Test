import numpy as np
import pandas as pd
from scipy import stats

grup_a = pd.Series(np.random.randint(1, 80, size=30))
grup_b = pd.Series(np.random.randint(20, 100, size=30))

t_istatistik, p_deger = stats.ttest_ind(grup_a, grup_b)

print("=" * 48)
print("📌 BAĞIMSIZ İKİ ÖRNEKLEM T-TESTİ")
print("=" * 48)
print(f"Grup A Ortalaması   : {grup_a.mean():.2f}")
print(f"Grup B Ortalaması   : {grup_b.mean():.2f}")
print(f"Fark                : {abs(grup_a.mean() - grup_b.mean()):.2f}")
print("-" * 48)
print(f"T İstatistiği       : {t_istatistik:.4f}")
print(f"P Değeri            : {p_deger:.4f}")
print("-" * 48)
if p_deger < 0.05:
    print("✅ H0 REDDEDİLDİ! İki grubun ortalaması farklı.")
else:
    print("❌ H0 KABUL EDİLDİ! İki grubun ortalaması eşit sayılır.")
print("=" * 48)
