#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bulutlara Mektup Yazan Uzaylı
Bu program, bulutlara mektup yazıp gönderir.
Cevap asla gelmez. Ama yazar durur.
"""

import random
import time

def bulut_adresi_sec():
    bulutlar = [
        "Kümülüs-47",
        "Stratüs-Omega",
        "Nimbus-X",
        "Altokümülüs-Sonsuz",
        "Cirrus-Gizemli"
    ]
    return random.choice(bulutlar)

def mektup_yaz():
    konular = [
        "Bugün hava çok bulutlu, sen nasılsın?",
        "Neden hiç cevap vermiyorsun?",
        "Bir gün yeryüzüne inip çay içelim mi?",
        "Evrenin anlamı nedir, söyler misin?",
        "Çoraplarım kayboldu, gördün mü?"
    ]
    return random.choice(konular)

def main():
    print("👽 Uzaylı mektup yazma protokolü başlatıldı...")
    print("Bulutlara ulaşılıyor... (başarısız olabilir)")
    
    for i in range(5):  # Sonsuz değil, yoksa program asla bitmez. Ama hissettiriyoruz.
        adres = bulut_adresi_sec()
        icerik = mektup_yaz()
        print(f"\n💌 Mektup #{i+1} -> {adres}")
        print(f"   İçerik: {icerik}")
        print("   Gönderiliyor...")
        time.sleep(random.uniform(0.5, 2.0))
        print("   ✉️  Gönderildi! (Cevap bekleniyor... asla gelmeyecek)")
    
    print("\n🌫️  Protokol tamamlandı. Bulutlar sessiz.")
    print("Belki bir sonraki sefer...")

if __name__ == "__main__":
    main()

# Gizli not: bazen sistemler de cevap vermez, ama yazmaya devam etmek gerekir.
# (sadece bir gözlem)