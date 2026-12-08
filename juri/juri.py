"""
JÜRİ — tüm takımları gizli veriyle ölçer ve sıralamayı çıkarır.

Klasör yapısı:
    takimlar/<takim_adi>/rapor.py      (her takımın teslim ettiği dosya)
    juri_puanlari.csv                  (jürinin doldurduğu puanlar)

Kullanım:
    python juri.py

Puanlama (100):
    Hız      50  (başlangıç koduna göre kaç kat hızlandı, aşağıdaki tabloya göre)
    Kod      20  (jüri: okunabilir mi, anlaşılır mı)
    Sunum    15  (jüri: Yeşil Rapor + 1 dakikalık sunum)
    Su       15  (kalan kova x 3)
Gizli veride KALDI alan takım hız ve su puanı alamaz.
"""
import csv
import os
import statistics
import sys
import tempfile

BURASI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BURASI, "..", "ogrenci"))
from hakem import olc  # noqa: E402  (öğrencilerin hakemiyle aynı ölçüm)

VERI = os.path.join(BURASI, "gizli", "sensor_verisi.csv")
SENSORLER = os.path.join(BURASI, "gizli", "sensorler.csv")
REFERANS = os.path.join(BURASI, "gizli", "gizli_referans_rapor.json")
BASLANGIC = os.path.join(BURASI, "..", "ogrenci", "rapor.py")

# (en az kaç kat, puan)
HIZ_TABLOSU = [(50, 50), (25, 40), (10, 30), (5, 20), (2, 10)]


def hiz_puani(kat):
    for esik, puan in HIZ_TABLOSU:
        if kat >= esik:
            return puan
    return 0


def sayi(x):
    try:
        return float(str(x).replace(",", "."))
    except ValueError:
        return 0.0


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    print("Başlangıç kodu ölçülüyor (yaklaşık 10-30 s)...")
    baz = olc(BASLANGIC, VERI, SENSORLER, REFERANS, tempfile.mkdtemp(prefix="baslangic_"))
    if not baz["dogru"]:
        sys.exit("Başlangıç kodu gizli referansla uyuşmuyor! Referansı yeniden üretin.")
    print(f"  Başlangıç: {baz['sure']:.2f} s\n")

    juri = {}
    yol = os.path.join(BURASI, "juri_puanlari.csv")
    if os.path.exists(yol):
        with open(yol, encoding="utf-8-sig") as f:
            for satir in csv.DictReader(f):
                juri[satir["takim"].strip()] = satir

    takimlar_klasoru = os.path.join(BURASI, "takimlar")
    takimlar = sorted(d for d in os.listdir(takimlar_klasoru)
                      if os.path.exists(os.path.join(takimlar_klasoru, d, "rapor.py")))
    if not takimlar:
        sys.exit("takimlar/<takim_adi>/rapor.py bulunamadı.")

    sonuclar = []
    for takim in takimlar:
        program = os.path.join(takimlar_klasoru, takim, "rapor.py")
        print(f"{takim} ölçülüyor...")
        olcumler = [olc(program, VERI, SENSORLER, REFERANS, os.path.dirname(program), zaman_asimi=120)
                    for _ in range(3)]
        dogru = all(o["dogru"] for o in olcumler)
        sure = statistics.median(o["sure"] for o in olcumler)
        if not dogru:
            for fark in next(o for o in olcumler if not o["dogru"])["farklar"][:3]:
                print("   -", fark)
        j = juri.get(takim, {})
        kat = baz["sure"] / max(sure, 0.01) if dogru else 0
        kova = min(5, max(0, int(sayi(j.get("kalan_kova", 0)))))
        s = {
            "takim": takim,
            "durum": "GEÇTİ" if dogru else "KALDI",
            "sure": sure,
            "kat": kat,
            "hiz": hiz_puani(kat) if dogru else 0,
            "kod": min(20, sayi(j.get("kod", 0))),
            "sunum": min(15, sayi(j.get("sunum", 0))),
            "su": kova * 3 if dogru else 0,
        }
        s["toplam"] = s["hiz"] + s["kod"] + s["sunum"] + s["su"]
        sonuclar.append(s)

    sonuclar.sort(key=lambda s: (-s["toplam"], s["sure"]))

    basliklar = ["Sıra", "Takım", "Doğruluk", "Süre (s)", "Kat", "Hız /50", "Kod /20", "Sunum /15", "Su /15", "TOPLAM"]
    satirlar = []
    for i, s in enumerate(sonuclar, 1):
        satirlar.append([str(i), s["takim"], s["durum"], f"{s['sure']:.2f}", f"{s['kat']:.1f}",
                         str(s["hiz"]), f"{s['kod']:g}", f"{s['sunum']:g}", str(s["su"]), f"{s['toplam']:g}"])

    print(f"\nBaşlangıç kodu: {baz['sure']:.2f} s\n")
    genislik = [max(len(b), *(len(r[k]) for r in satirlar)) for k, b in enumerate(basliklar)]
    print("  ".join(b.ljust(w) for b, w in zip(basliklar, genislik)))
    for r in satirlar:
        print("  ".join(c.ljust(w) for c, w in zip(r, genislik)))

    with open(os.path.join(BURASI, "siralama.md"), "w", encoding="utf-8") as f:
        f.write("# Yeşil Kod Maratonu — Sıralama\n\n")
        f.write(f"Başlangıç kodu: {baz['sure']:.2f} s\n\n")
        f.write("| " + " | ".join(basliklar) + " |\n")
        f.write("|" + "---|" * len(basliklar) + "\n")
        for r in satirlar:
            f.write("| " + " | ".join(r) + " |\n")
    print("\nsiralama.md yazıldı (projeksiyonda gösterebilirsiniz).")


if __name__ == "__main__":
    main()
