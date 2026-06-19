## 🧪 T-Testi (T-Test)

Bir ya da iki grubun ortalamaları arasında istatistiksel olarak
anlamlı bir fark olup olmadığını test eder.

**3 Farklı Türü Var:**

1. **Tek Örneklem** → Grubun ortalaması belirli bir değere eşit mi?
2. **Bağımsız** → İki farklı grubun ortalaması birbirinden farklı mı?
3. **Bağımlı (Paired)** → Aynı gruba önce-sonra ölçümde fark var mı?

**Kodda ne yaptım?**
1. Her tür için rastgele veriler oluşturdum
2. scipy ile t istatistiği ve p değerini hesapladım
3. P değerine göre H0 hipotezini kabul ya da reddettim ✅

**P Değeri Yorumu:**
- P < 0.05 → Fark istatistiksel olarak anlamlı (H0 reddedilir) ✅
- P ≥ 0.05 → Fark istatistiksel olarak anlamsız (H0 kabul edilir) ❌

**Kullanılan kütüphaneler:** `numpy`, `pandas`, `scipy`
