"""
Fındık Bahçesi Nem Raporu  —  YEŞİL SÜRÜM (örnek çözüm, jüri için)

Değişenler:
  Kart 1: günlük dosyası tamamen kaldırıldı.
  Kart 2: veri dosyası yalnızca BİR kez okunuyor; her şey tek döngüde toplanıyor.
  Kart 3: nem ortalaması bir kez hesaplanıp yeniden kullanılıyor.
  Bonus : aktif sensörler listede değil kümede (set) tutuluyor.
"""
import csv
import json
import sys

VERI_DOSYASI, SENSOR_DOSYASI, CIKTI_DOSYASI = sys.argv[1], sys.argv[2], sys.argv[3]

# Aktif sensörler (küme: "var mı?" sorusu çok hızlı)
aktifler = set()
with open(SENSOR_DOSYASI, encoding="utf-8") as f:
    for satir in csv.DictReader(f):
        if satir["durum"] == "AKTIF":
            aktifler.add(satir["sensor_id"])

toplam = 0
gecerli = 0
sensor = {}   # sensor_id -> {"kayit", "nem_toplam", "nem_min", "nem_max", "sulama"}
gunluk = {}   # gün -> toplam sulama

# Dosyayı tek kez oku, her satırı tek kez işle
with open(VERI_DOSYASI, encoding="utf-8") as f:
    for satir in csv.DictReader(f):
        toplam += 1
        sid = satir["sensor_id"]
        if sid not in aktifler:
            continue
        try:
            nem = float(satir["nem"])
        except ValueError:
            continue
        if not 0 <= nem <= 100:
            continue
        gecerli += 1
        sulama = float(satir["sulama_litre"])

        if sid not in sensor:
            sensor[sid] = {"kayit": 0, "nem_toplam": 0.0, "nem_min": nem, "nem_max": nem, "sulama": 0.0}
        s = sensor[sid]
        s["kayit"] += 1
        s["nem_toplam"] += nem
        s["nem_min"] = min(s["nem_min"], nem)
        s["nem_max"] = max(s["nem_max"], nem)
        s["sulama"] += sulama

        gun = satir["zaman"][:10]
        gunluk[gun] = gunluk.get(gun, 0.0) + sulama

sensorler = {}
kritik = []
for sid in sorted(sensor):
    s = sensor[sid]
    ortalama = s["nem_toplam"] / s["kayit"]
    sensorler[sid] = {
        "kayit": s["kayit"],
        "nem_ort": round(ortalama, 2),
        "nem_min": round(s["nem_min"], 2),
        "nem_max": round(s["nem_max"], 2),
        "sulama_toplam": round(s["sulama"], 2),
    }
    if ortalama < 30:
        kritik.append(sid)

rapor = {
    "toplam_satir": toplam,
    "gecerli_kayit": gecerli,
    "gecersiz_kayit": toplam - gecerli,
    "sensorler": sensorler,
    "gunluk_sulama": {gun: round(gunluk[gun], 2) for gun in sorted(gunluk)},
    "kritik_sensorler": kritik,
}
with open(CIKTI_DOSYASI, "w", encoding="utf-8") as f:
    json.dump(rapor, f, ensure_ascii=False, indent=2)
print("Rapor yazildi:", CIKTI_DOSYASI)
