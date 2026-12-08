"""
HAKEM — programınızı çalıştırır, ölçer ve sonucu kontrol eder.

Kullanım:
    python hakem.py                 (rapor.py dosyasını ölçer)
    python hakem.py yeni_rapor.py   (başka bir dosyayı ölçer)

Ekrana yazdıkları:
    Süre, tahmini enerji, klasöre yazılan gereksiz dosya boyutu
    ve çıktının doğru olup olmadığı (GEÇTİ / KALDI).
Her ölçüm olcumler.txt dosyasına eklenir; böylece ilerlemenizi görürsünüz.
Programınızın ürettiği rapor cikti.json olarak bu klasöre kopyalanır.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

GUC_WATT = 15        # enerji tahmini: süre x 15 W
TOLERANS = 0.011     # sayılarda ±0,01 fark kabul edilir


def karsilastir(beklenen, gelen, yol="rapor"):
    """İki raporu karşılaştırır, farkların listesini döndürür."""
    if isinstance(beklenen, dict):
        if not isinstance(gelen, dict):
            return [f"{yol}: sözlük bekleniyordu"]
        farklar = []
        for anahtar in beklenen:
            if anahtar not in gelen:
                farklar.append(f"{yol}.{anahtar}: eksik")
            else:
                farklar += karsilastir(beklenen[anahtar], gelen[anahtar], f"{yol}.{anahtar}")
        for anahtar in gelen:
            if anahtar not in beklenen:
                farklar.append(f"{yol}.{anahtar}: fazla")
        return farklar
    if isinstance(beklenen, list):
        if beklenen != gelen:
            return [f"{yol}: beklenen {beklenen}, gelen {gelen}"]
        return []
    if isinstance(beklenen, (int, float)) and isinstance(gelen, (int, float)):
        if abs(beklenen - gelen) > TOLERANS:
            return [f"{yol}: beklenen {beklenen}, gelen {gelen}"]
        return []
    if beklenen != gelen:
        return [f"{yol}: beklenen {beklenen!r}, gelen {gelen!r}"]
    return []


def klasor_boyutu(klasor):
    toplam = 0
    for kok, _, dosyalar in os.walk(klasor):
        for d in dosyalar:
            try:
                toplam += os.path.getsize(os.path.join(kok, d))
            except OSError:
                pass
    return toplam


def olc(program, veri, sensorler, referans, klasor, zaman_asimi=600):
    """Programı bir kez çalıştırır. Sonucu sözlük olarak döndürür."""
    cikti = os.path.join(tempfile.mkdtemp(prefix="hakem_"), "cikti.json")
    komut = [sys.executable, program, veri, sensorler, cikti]

    once = klasor_boyutu(klasor)
    baslangic = time.perf_counter()
    try:
        p = subprocess.run(komut, cwd=klasor, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=zaman_asimi)
        hata = p.stderr if p.returncode != 0 else ""
    except subprocess.TimeoutExpired:
        hata = f"zaman aşımı ({zaman_asimi} s)"
    sure = time.perf_counter() - baslangic
    disk_mb = max(0, klasor_boyutu(klasor) - once) / 1024 / 1024

    if hata:
        farklar = ["program hata verdi:\n" + hata[-1500:]]
    else:
        with open(referans, encoding="utf-8") as f:
            beklenen = json.load(f)
        try:
            with open(cikti, encoding="utf-8") as f:
                gelen = json.load(f)
            farklar = karsilastir(beklenen, gelen)
        except FileNotFoundError:
            farklar = ["çıktı dosyası oluşmadı"]
        except json.JSONDecodeError as e:
            farklar = [f"çıktı geçerli JSON değil: {e}"]

    return {"sure": sure, "enerji": sure * GUC_WATT, "disk_mb": disk_mb,
            "dogru": not farklar, "farklar": farklar, "cikti": cikti}


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    burasi = os.path.dirname(os.path.abspath(__file__))
    program = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(burasi, "rapor.py"))
    if not os.path.exists(program):
        sys.exit(f"Dosya bulunamadı: {program}")

    print(f"Ölçülüyor: {os.path.basename(program)} ... (savurgan sürüm 10-30 saniye sürebilir)")
    s = olc(program,
            os.path.join(burasi, "veri", "sensor_verisi.csv"),
            os.path.join(burasi, "veri", "sensorler.csv"),
            os.path.join(burasi, "referans", "referans_rapor.json"),
            os.path.dirname(program))

    # Önceki ölçümler
    gecmis_dosyasi = os.path.join(burasi, "olcumler.txt")
    ilk_sure = None
    if os.path.exists(gecmis_dosyasi):
        with open(gecmis_dosyasi, encoding="utf-8") as f:
            for satir in f:
                parca = satir.split(";")
                if len(parca) >= 3 and parca[2].strip() == "GEÇTİ":
                    ilk_sure = float(parca[1])
                    break

    print()
    print("================ HAKEM SONUCU ================")
    print(f" Doğruluk       : {'GEÇTİ' if s['dogru'] else 'KALDI'}")
    for fark in s["farklar"][:8]:
        print(f"    - {fark}")
    print(f" Süre           : {s['sure']:.2f} s")
    print(f" Tahmini enerji : {s['enerji']:.1f} J   (süre x {GUC_WATT} W)")
    print(f" Klasöre yazılan: {s['disk_mb']:.2f} MB")
    if ilk_sure and s["dogru"]:
        print(f" İlk ölçüme göre: {ilk_sure / max(s['sure'], 0.01):.1f} kat hızlı")
    print("==============================================")

    # Programın ürettiği raporu öğrencinin klasörüne kopyala
    hedef = os.path.join(burasi, "cikti.json")
    if os.path.exists(s["cikti"]):
        shutil.copyfile(s["cikti"], hedef)
        print("Programınızın ürettiği rapor : cikti.json")
        print("Doğru rapor                  : referans/referans_rapor.json")
        if not s["dogru"]:
            print("KALDI aldınız: bu iki dosyayı yan yana açıp farkı bulun.")
    elif os.path.exists(hedef):
        os.remove(hedef)  # eski, yanıltıcı bir çıktı kalmasın

    with open(gecmis_dosyasi, "a", encoding="utf-8") as f:
        f.write(f"{time.strftime('%H:%M')};{s['sure']:.2f};{'GEÇTİ' if s['dogru'] else 'KALDI'};"
                f"{s['disk_mb']:.2f} MB;{os.path.basename(program)}\n")
    print("Ölçüm olcumler.txt dosyasına eklendi.")


if __name__ == "__main__":
    main()
