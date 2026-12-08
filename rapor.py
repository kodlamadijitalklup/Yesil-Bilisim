"""
Fındık Bahçesi Nem Raporu  —  SAVURGAN SÜRÜM

Bu program DOĞRU sonuç üretir ama bilgisayarı gereksiz yere yorar.
Göreviniz: rapor aynı kalsın, program daha az enerji harcasın.

Çalıştırma:
    python rapor.py veri/sensor_verisi.csv veri/sensorler.csv cikti.json
"""
import csv
import json
import sys

VERI_DOSYASI = sys.argv[1]
SENSOR_DOSYASI = sys.argv[2]
CIKTI_DOSYASI = sys.argv[3]


# ---------------------------------------------------------------
# Dosya okuma
# ---------------------------------------------------------------
def olcumleri_oku():
    """sensor_verisi.csv dosyasındaki tüm satırları liste olarak döndürür."""
    satirlar = []
    with open(VERI_DOSYASI, encoding="utf-8") as f:
        for satir in csv.DictReader(f):
            satirlar.append(satir)
    return satirlar


def aktif_sensorleri_oku():
    """sensorler.csv dosyasından durumu AKTIF olan sensörlerin listesini döndürür."""
    aktifler = []
    with open(SENSOR_DOSYASI, encoding="utf-8") as f:
        for satir in csv.DictReader(f):
            if satir["durum"] == "AKTIF":
                aktifler.append(satir["sensor_id"])
    return aktifler


# ---------------------------------------------------------------
# Günlük (log) dosyası                         --> KART 1
# ---------------------------------------------------------------
def gunluge_yaz(mesaj):
    # Her mesaj için dosyayı aç, bir satır yaz, kapat.
    with open("islem_gunlugu.log", "a", encoding="utf-8") as g:
        g.write(mesaj + "\n")


# ---------------------------------------------------------------
# Bir satır geçerli mi?
# ---------------------------------------------------------------
def gecerli_mi(satir, aktifler):
    if satir["sensor_id"] not in aktifler:
        return False
    try:
        nem = float(satir["nem"])
    except ValueError:
        return False
    return 0 <= nem <= 100


# ---------------------------------------------------------------
# Hesaplamalar
# ---------------------------------------------------------------
def sensor_ozeti(sensor_id):
    """Bir sensörün kayıt sayısı, nem ortalaması, en düşük/en yüksek nemi ve toplam sulaması."""
    satirlar = olcumleri_oku()          # --> KART 2: her sensör için dosya baştan okunuyor
    aktifler = aktif_sensorleri_oku()
    nemler = []
    sulama = 0.0
    for satir in satirlar:
        if satir["sensor_id"] == sensor_id and gecerli_mi(satir, aktifler):
            nemler.append(float(satir["nem"]))
            sulama += float(satir["sulama_litre"])
    if len(nemler) == 0:
        return None
    return {
        "kayit": len(nemler),
        "nem_ort": sum(nemler) / len(nemler),
        "nem_min": min(nemler),
        "nem_max": max(nemler),
        "sulama_toplam": sulama,
    }


def gunleri_bul():
    """Verideki günlerin sıralı listesi (zaman alanının ilk 10 karakteri)."""
    gunler = []
    for satir in olcumleri_oku():       # --> KART 2
        gun = satir["zaman"][:10]
        if gun not in gunler:
            gunler.append(gun)
    return sorted(gunler)


def gunun_sulamasi(gun):
    """Bir günde geçerli satırlarda kullanılan toplam sulama."""
    aktifler = aktif_sensorleri_oku()
    toplam = 0.0
    for satir in olcumleri_oku():       # --> KART 2: her gün için dosya baştan okunuyor
        if satir["zaman"][:10] == gun and gecerli_mi(satir, aktifler):
            toplam += float(satir["sulama_litre"])
    return toplam


# ---------------------------------------------------------------
# Ana program
# ---------------------------------------------------------------
def yuvarla(sozluk):
    return {anahtar: round(deger, 2) for anahtar, deger in sozluk.items()}


def main():
    satirlar = olcumleri_oku()
    aktifler = aktif_sensorleri_oku()

    # 1) Geçerli / geçersiz satırları say
    gecerli = 0
    gecersiz = 0
    for satir in satirlar:
        gunluge_yaz("inceleniyor: " + str(satir))     # --> KART 1
        if gecerli_mi(satir, aktifler):
            gecerli += 1
        else:
            gecersiz += 1
            gunluge_yaz("GECERSIZ satir")             # --> KART 1

    # 2) Sensör özetleri
    sensorler = {}
    for sensor_id in sorted(aktifler):
        ozet = sensor_ozeti(sensor_id)
        if ozet is not None:
            sensorler[sensor_id] = yuvarla(ozet)

    # 3) Günlük sulama
    gunluk = {}
    for gun in gunleri_bul():
        gunluk[gun] = round(gunun_sulamasi(gun), 2)

    # 4) Kritik sensörler: nem ortalaması 30'un altında olanlar
    kritik = []
    for sensor_id in sensorler:
        if sensor_ozeti(sensor_id)["nem_ort"] < 30:   # --> KART 3: bu değer zaten hesaplanmıştı
            kritik.append(sensor_id)

    rapor = {
        "toplam_satir": len(satirlar),
        "gecerli_kayit": gecerli,
        "gecersiz_kayit": gecersiz,
        "sensorler": sensorler,
        "gunluk_sulama": gunluk,
        "kritik_sensorler": kritik,
    }
    with open(CIKTI_DOSYASI, "w", encoding="utf-8") as f:
        json.dump(rapor, f, ensure_ascii=False, indent=2)
    print("Rapor yazildi:", CIKTI_DOSYASI)


main()
