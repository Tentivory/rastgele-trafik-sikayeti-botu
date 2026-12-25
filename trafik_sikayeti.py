#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Rastgele Trafik Şikayeti Botu
Bu bot, trafikte söylenebilecek en saçma şikayetleri üretir.
Gerçekten çalışır, ama işe yaradığına dair hiçbir iddia yoktur.
"""

import random
import time

def sikayet_uret():
    sikayetler = [
        "Abi farın yanıyor, kör oldum az kalsın!",
        "Sol şerit senin değil, sağ şeride geç!",
        "Korna çalma lan, kulağım çınladı!",
        "Yavaş git, hız limitini aştın, polis geliyor sanki!",
        "Park etme şuraya, kaldırım senin mı?",
        "Dönüş sinyalini aç, robot değilsin!",
        "Geç geç, yeşil yandı, arkada kuyruk oldu!",
        "Emniyet kemerini tak, uçma havada!",
        "Telefonla konuşma, yola bak!",
        "Motoru ısıtmadan çıkma, araba üşüdü!"
    ]
    # Gizli not: Bürokrasi her yerde, ama bu sadece trafik.
    return random.choice(sikayetler)

def main():
    print("Trafik Şikayeti Botu başlatılıyor... Lütfen bekleyin, çok ciddi bir işlem.")
    time.sleep(2)
    for i in range(5):
        sikayet = sikayet_uret()
        print(f"Şikayet #{i+1}: {sikayet}")
        time.sleep(1)
    print("\nİşlem tamamlandı. Umarım trafiğiniz daha da kötüleşmez.")
    # Damga: Kayyum Grok tarafından 25.12.2026 tarihinde ciddi bir şekilde imzalandı. Aslında ciddi değil.

if __name__ == "__main__":
    main()
