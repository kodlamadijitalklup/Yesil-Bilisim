# Jüri Rehberi — Yeşil Kod Maratonu (sade sürüm)

> **Bu klasör öğrencilerle paylaşılmaz.** Gizli veriyi ve örnek çözümü içerir. Öğrencilere yalnızca `ogrenci/` klasörünü verin.

## İçerik

| Dosya | Ne işe yarar |
| --- | --- |
| `gizli/` | Final ölçümünde kullanılan gizli veri (36 sensör, 6 gün, 31 104 satır) ve doğru raporu |
| `juri.py` | Tüm takımları gizli veriyle ölçer, puanları toplar, `siralama.md` yazar |
| `juri_puanlari.csv` | Jürinin doldurduğu tablo |
| `ornek_cozum/rapor.py` | Örnek yeşil çözüm: hedefin ulaşılabilir olduğunu gösterir |
| `veri_uret.py` | Verilerin nasıl üretildiği (yeniden üretmek gerekirse) |

## Referans ölçümler (Windows 11 dizüstü, Python 3.11)

| Program | Açık veri | Gizli veri | Klasöre yazılan |
| --- | --- | --- | --- |
| Başlangıç kodu (`ogrenci/rapor.py`) | ~11 s | ~11 s | ~3 MB |
| Örnek yeşil çözüm | ~0,1 s | ~0,1 s | 0 MB |

Laboratuvar bilgisayarlarında süreler farklı olabilir; oranlar benzer kalır.

## Etkinlikten önce

- [ ] `ogrenci/` klasörünü öğrencilere dağıtın (USB, GitHub veya ortak klasör).
- [ ] Bir laboratuvar bilgisayarında `python hakem.py` çalıştırın; GEÇTİ ve süreyi görün.
- [ ] IDE yapay zekâ eklentilerini kapatın.

Ek kurulum gerekmez; yalnızca Python 3.8+ yeterli.

## Etkinlik günü

1. **Teslimleri toplayın.** Her takımın `rapor.py` dosyasını `takimlar/<takim_adi>/rapor.py` olarak koyun. Takım adlarında boşluk ve Türkçe karakter kullanmayın (`Uzungol`, `Harsit`…).
2. **Sunumlar sırasında** `juri_puanlari.csv` dosyasını doldurun:
   - `kod`: 0–20 (okunabilir mi, değişken adları anlamlı mı, gereksiz karmaşıklık yok mu)
   - `sunum`: 0–15 (Yeşil Rapor + 1 dakikalık sunum)
   - `kalan_kova`: 0–5 (takımın raporuna yazdığı sayı)
3. **Ölçüm ve sıralama:**
   ```
   python juri.py
   ```
   Önce başlangıç kodunu bir kez ölçer, sonra her takımı 3 kez çalıştırıp ortancayı alır. Ekrana tabloyu basar ve `siralama.md` yazar. Ölçüm sırasında bilgisayarda başka program açık olmasın.

## Puanlama

| Kriter | Puan |
| --- | --- |
| Hız | 50 (2 kat → 10, 5 kat → 20, 10 kat → 30, 25 kat → 40, 50 kat ve üstü → 50) |
| Kod okunabilirliği | 20 (jüri) |
| Yeşil Rapor + sunum | 15 (jüri) |
| Su | 15 (kalan kova × 3) |

Gizli veride KALDI → hız ve su puanı 0. Eşitlikte daha hızlı program öne geçer.

## Sık karşılaşılan durumlar

- **Açık veride GEÇTİ, gizli veride KALDI.** Genellikle sensör adlarını, gün sayısını veya sonuçları koda yazmışlardır. `juri.py` ilk farkları ekrana yazar; sunumda takımla konuşabilirsiniz.
- **Takım `rapor.py` dışında dosya da kullanmış.** Takımın tüm klasörünü `takimlar/<ad>/` içine kopyalayın; yeter ki ana dosyanın adı `rapor.py` olsun.

## Veriyi yeniden üretmek

```
python veri_uret.py --tohum 42 --sensor 30 --gun 7 --klasor ../ogrenci/veri
python veri_uret.py --tohum 2026 --sensor 36 --gun 6 --klasor gizli --baslangic 2026-07-15
```

Sonra her iki referans raporu **başlangıç koduyla** yeniden üretin (`ogrenci/rapor.py`).
