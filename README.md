# Yeşil Kod Maratonu — Su Kovası Mücadelesi 🌱

Bir fındık bahçesine 30 toprak sensörü kurduk. Sensörler 7 gün boyunca 10 dakikada bir **nem** ve **sulama** bilgisi gönderdi (yaklaşık 30 bin satır).

`rapor.py` bu veriden bir rapor üretiyor. Program **doğru** çalışıyor ama **savurgan**: gereksiz yere uzun sürüyor ve klasörünüze kimsenin okumadığı bir günlük dosyası yazıyor.

**Göreviniz:** Rapor aynı kalsın, program daha hızlı ve daha az enerjiyle çalışsın.

---

## 1. Başlarken

Terminali bu klasörde açın ve yazın:

```
python hakem.py
```

Hakem `rapor.py` dosyasını çalıştırır ve size şunu gösterir:

```
================ HAKEM SONUCU ================
 Doğruluk       : GEÇTİ
 Süre           : 11.20 s
 Tahmini enerji : 168.0 J   (süre x 15 W)
 Klasöre yazılan: 3.20 MB
==============================================
Programınızın ürettiği rapor : cikti.json
Doğru rapor                  : referans/referans_rapor.json
```

- **GEÇTİ** = raporunuz doğru. **KALDI** = bir şeyi bozdunuz, hakem neyin yanlış olduğunu yazar.
- Her ölçüm `olcumler.txt` dosyasına kaydedilir. Hakem, ilk ölçümünüze göre **kaç kat hızlandığınızı** da söyler.

> İlk iş: hiçbir şeyi değiştirmeden bir kez ölçün. Başlangıç değerinizi bilmeden ilerlemenizi göremezsiniz.

### Programın ürettiği rapor nerede?

`rapor.py` iki CSV dosyasını okur ve sonuçları **`cikti.json`** adlı bir dosyaya yazar. `python hakem.py` komutunu her çalıştırdığınızda bu dosya klasörünüzde yeniden oluşur. Dosyayı herhangi bir metin editöründe açabilirsiniz:

```
cikti.json                      <- sizin programınızın ürettiği rapor
referans/referans_rapor.json    <- doğru rapor (orijinal programın ürettiği)
```

Hakem bu iki dosyayı karşılaştırır. **KALDI** alırsanız ikisini yan yana açın ve farkı bulun. Hakemin ekrana yazdığı satır size nereye bakacağınızı söyler. Örneğin `rapor.sensorler.S04.nem_ort: beklenen 27.53, gelen 27.9` yazıyorsa, S04 sensörünün nem ortalamasına bakın.

İsterseniz programı hakem olmadan da çalıştırabilirsiniz:

```
python rapor.py veri/sensor_verisi.csv veri/sensorler.csv cikti.json
```

## 2. Dosyalar

| Dosya | Ne işe yarar |
| --- | --- |
| `rapor.py` | Hızlandıracağınız program (yaklaşık 150 satır) |
| `hakem.py` | Ölçer ve kontrol eder. **Değiştirmeyin.** |
| `veri/sensor_verisi.csv` | Sensor Verisi: `zaman, sensor_id, nem, sulama_litre` |
| `veri/sensorler.csv` | Sensör listesi: `sensor_id, durum` (AKTIF / PASIF) |
| `referans/referans_rapor.json` | Doğru rapor (hakem bununla karşılaştırır) |
| `cikti.json` | Sizin programınızın ürettiği rapor (hakemi çalıştırınca oluşur) |
| `IPUCLARI.md` | İpuçları (her biri **1 kova**) |
| `YESIL_RAPOR_SABLONU.md` | Teslimde dolduracağınız kısa rapor |

## 3. Rapor ne hesaplıyor?

Bir satır **geçerli** sayılırsa: sensörü `sensorler.csv` içinde **AKTIF** olmalı ve `nem` 0 ile 100 arasında bir sayı olmalı. Geçersiz satırlar hesaplara katılmaz.

| Alan | Anlamı |
| --- | --- |
| `toplam_satir`, `gecerli_kayit`, `gecersiz_kayit` | Satır sayıları |
| `sensorler` | Her sensör için: kayıt sayısı, nem ortalaması, en düşük ve en yüksek nem, toplam sulama |
| `gunluk_sulama` | Her gün kullanılan toplam su |
| `kritik_sensorler` | Nem ortalaması 30'un altında olan sensörler |

## 4. Görev kartları

`rapor.py` içinde bilerek bırakılmış **3 savurganlık** var. Kodda `--> KART 1`, `--> KART 2`, `--> KART 3` yazan yerlere bakın.

**Kart 1 — Gereksiz disk yazımı.**
Program her satır için `islem_gunlugu.log` dosyasını açıp kapatıyor. Bu dosyayı kimse okumuyor.
*Yeşil ilke: Kimsenin kullanmayacağı veriyi üretmeyin.*

**Kart 2 — Aynı dosyayı tekrar tekrar okumak.**
Veri dosyası her sensör ve her gün için baştan okunuyor. Bir çalıştırmada kaç kez okunduğunu sayın!
*Yeşil ilke: Veriyi bir kez okuyun, bir kez işleyin.*

**Kart 3 — Hesaplanmışı yeniden hesaplamak.**
Kritik sensörleri bulurken, zaten hesaplanmış olan nem ortalaması baştan hesaplanıyor.
*Yeşil ilke: Bir kez hesaplayın, saklayın, yeniden kullanın.*

**Bonus — Tek döngü.** Bütün hesapları dosyayı **tek bir kez** okurken yapabilir misiniz? Başaran takımlar 100 kat hızlanabilir.

> Her değişiklikten sonra `python hakem.py` çalıştırın. Hızlı ama **KALDI** alan program puan alamaz.

## 5. Kurallar

1. Program Python ile yazılır ve adı `rapor.py` olarak kalır.
2. Programınızı hızlandırın ama **sonucu değiştirmeyin**: ürettiğiniz `cikti.json`, doğru rapordaki (`referans/referans_rapor.json`) değerlerle aynı olmalı. Hakem sayılarda ±0,01'lik küçük farkları kabul eder (örneğin 48.21 yerine 48.22 sorun değildir).
3. **Final ölçümü gizli veriyle yapılır** (sensör sayısı ve tarihler farklı). Sonucu koda yazan veya sensör adlarını koda gömen program KALDI alır. Genel çözüm yazın.
4. `hakem.py` dosyasını değiştirmek yasaktır.

## 6. Su Kovası: yapay zekâ bütçesi

Yapay zekâ kullanmak serbest, ama her takımın yalnızca **5 kova suyu** var.

| Ne yaptınız | Bedeli |
| --- | --- |
| Yapay zekâya bir soru sormak | 1 kova |
| `IPUCLARI.md` içinden bir ipucu açmak | 1 kova |
| Teslimde kalan her kova | **+3 puan** |

- Kovalar bitince yapay zekâ kullanılamaz.
- Takımda yalnızca **Su Sorumlusu** soru sorar ve kovaları sayar.
- Onur kuralı geçerlidir: kalan kova sayınızı raporunuza dürüstçe yazarsınız.

## 7. Takım rolleri (3–4 kişi)

| Rol | Görevi |
| --- | --- |
| Kaptan | Zamanı yönetir, sunumu yapar |
| Su Sorumlusu | Yapay zekâya soru soran tek kişi, kovaları sayar |
| Ölçümcü | Her değişiklikten sonra `python hakem.py` çalıştırır |
| Kodcu(lar) | Kartları kodlar |

## 8. Zaman akışı (2 saat)

| Saat | Ne yapılır | Yapay zekâ |
| --- | --- | --- |
| 00:00–00:10 | Takımlar kurulur, kurallar anlatılır | Kapalı |
| 00:10–00:20 | Kodu okuyun, ilk ölçümü alın | Kapalı |
| 00:20–01:20 | **Kodlama** | Açık (5 kova) |
| 01:20–01:30 | Teslim: `rapor.py` + `YESIL_RAPOR.md` | Kapalı |
| 01:30–02:00 | Jüri ölçümü + takım başına 1-3 dakikalık sunum | — |


## 9. Puanlama (100 puan)

| Kriter | Puan |
| --- | --- |
| **Hız** (gizli veride, başlangıca göre) | 50 |
| Kodun okunabilirliği (jüri) | 20 |
| Yeşil Rapor ve sunum (jüri) | 15 |
| Su tasarrufu (kalan kova × 3) | 15 |

Hız puanı tablosu:

| Kaç kat hızlandınız? | 2 kat | 5 kat | 10 kat | 25 kat | 50 kat ve üstü |
| --- | --- | --- | --- | --- | --- |
| Puan | 10 | 20 | 30 | 40 | 50 |

Gizli veride **KALDI** alan takım hız ve su puanı alamaz.

---

İyi kodlamalar. Unutmayın: en yeşil kod, hiç çalışmasına gerek olmayan koddur. 🌱
