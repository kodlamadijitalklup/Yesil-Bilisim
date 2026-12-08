"""
Veri üretici (yalnızca jüri için).

Öğrenci verisi:  python veri_uret.py --tohum 42  --sensor 30 --gun 7 --klasor ../ogrenci/veri
Gizli veri:      python veri_uret.py --tohum 2026 --sensor 36 --gun 6 --klasor gizli --baslangic 2026-07-15
"""
import argparse
import csv
import os
import random
from datetime import datetime, timedelta


def uret(tohum, sensor_sayisi, gun, klasor, baslangic):
    rng = random.Random(tohum)
    os.makedirs(klasor, exist_ok=True)

    # Sensör listesi: birkaç tanesi PASIF
    sensorler = []
    for i in range(1, sensor_sayisi + 1):
        durum = "PASIF" if rng.random() < 0.15 else "AKTIF"
        sensorler.append((f"S{i:02d}", durum))
    with open(os.path.join(klasor, "sensorler.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["sensor_id", "durum"])
        w.writerows(sensorler)

    # 10 dakikada bir ölçüm
    t0 = datetime.strptime(baslangic, "%Y-%m-%d")
    adim_sayisi = gun * 24 * 6
    with open(os.path.join(klasor, "sensor_verisi.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["zaman", "sensor_id", "nem", "sulama_litre"])
        taban = {sid: 18 + rng.random() * 35 for sid, _ in sensorler}
        for k in range(adim_sayisi):
            zaman = (t0 + timedelta(minutes=10 * k)).strftime("%Y-%m-%d %H:%M")
            for sid, _ in sensorler:
                nem = taban[sid] + (rng.random() - 0.5) * 10
                nem_yazi = f"{nem:.1f}"
                sulama = round(rng.random() * 10, 1) if nem < 35 and rng.random() < 0.3 else 0.0
                r = rng.random()
                if r < 0.01:
                    nem_yazi = ""                                  # boş okuma
                elif r < 0.02:
                    nem_yazi = rng.choice(["150.0", "-5.0", "hata"])  # bozuk okuma
                sid_yazi = sid
                if rng.random() < 0.005:
                    sid_yazi = rng.choice(["S99", "s01", ""])      # tanımsız sensör
                w.writerow([zaman, sid_yazi, nem_yazi, f"{sulama:.1f}"])
    print(f"{klasor}: {len(sensorler)} sensör, {adim_sayisi * len(sensorler)} satır")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--tohum", type=int, default=42)
    p.add_argument("--sensor", type=int, default=30)
    p.add_argument("--gun", type=int, default=7)
    p.add_argument("--klasor", default="veri")
    p.add_argument("--baslangic", default="2026-06-01")
    a = p.parse_args()
    uret(a.tohum, a.sensor, a.gun, a.klasor, a.baslangic)
