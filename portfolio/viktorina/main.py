"""100 savolli viktorina o'yinining asosiy menyusi va ishga tushirish moduli."""

from __future__ import annotations

import sys
import time
import random

from oyin import (
  
    HAR_SAVOL_BALLI,
    HARFLAR,
    STANDART_SAVOL_SONI,
    daraja_aniqlash,
    javobni_tekshirish,
    savollar_bazasini_tekshirish,
    savollarni_tayyorlash,
    vaqtni_formatlash,
)
from storage import (
    REKORDLAR_FAYLI,
    eng_yaxshi_rekordlar,
    rekord_qoshish,
    rekordlarni_oqish,
    rekordlarni_tayyorlash,
)
MAQTOVLAR = [
    "Barakalla!",
    "Ajoyib!",
    "Zo'r!",
    "Gap yo'q!",
    "Sen uddalading!"
]

def konsol_kodlashni_sozlash() -> None:
    """Windows konsolida o'zbekcha harflar to'g'ri chiqishini ta'minlaydi."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stdin, "reconfigure"):
        sys.stdin.reconfigure(encoding="utf-8", errors="replace")


def chiziq_chiqarish(belgi: str = "=", uzunlik: int = 58) -> None:
    """Ajratuvchi chiziq chiqaradi."""
    print(belgi * uzunlik)


def rekordlarni_korsatish() -> None:
    """Saqlangan rekordlarni rekordlar.json faylidan o'qib ko'rsatadi."""
    chiziq_chiqarish()
    print("                  REKORDLAR JADVALI")
    chiziq_chiqarish()
    try:
        barcha_rekordlar = rekordlarni_oqish()
    except ValueError as xato:
        print(f"Xatolik: {xato}")
        return

    if not barcha_rekordlar:
        print("Hozircha saqlangan rekordlar yo‘q. Birinchi bo‘lib o‘ynang!")
        chiziq_chiqarish()
        return

    saralangan = eng_yaxshi_rekordlar(barcha_rekordlar)
    print(f"Jami saqlangan natijalar soni: {len(barcha_rekordlar)} ta")
    print(f"Fayl manzili: {REKORDLAR_FAYLI.name}\n")
    print(
        f"{'№':<3} {'Ism':<15} {'Ball':<10} {'To‘g‘ri':<9} {'Foiz':<8} {'Vaqt':<10} {'Sana'}"
    )
    chiziq_chiqarish("-")
    for orin, rekord in enumerate(saralangan[:15], start=1):
        ism = str(rekord.get("ism", "O'yinchi"))[:14]
        ball_matn = f"{rekord.get('ball', 0)}/{rekord.get('jami', 0)}"
        if "togri_javoblar" in rekord and "savollar_soni" in rekord:
            togri_matn = f"{rekord['togri_javoblar']}/{rekord['savollar_soni']}"
        else:
            togri_matn = "-"
        foiz_matn = f"{rekord.get('foiz', 0)}%"
        vaqt_matn = f"{rekord.get('vaqt_soniya', 0)} s"
        sana = str(rekord.get("sana", ""))
        print(
            f"{orin:<3} {ism:<15} {ball_matn:<10} {togri_matn:<9} "
            f"{foiz_matn:<8} {vaqt_matn:<10} {sana}"
        )

    if len(saralangan) > 15:
        print(f"\n... va yana {len(saralangan) - 15} ta natija {REKORDLAR_FAYLI.name} da saqlangan.")
    chiziq_chiqarish()


def qoidalarni_korsatish() -> None:
    """O'yin qoidalarini ekranga chiqaradi."""
    chiziq_chiqarish()
    print("                    O‘YIN QOIDALARI")
    chiziq_chiqarish()
    print("1. Bazada jami 100 ta turli mavzudagi savol mavjud.")
    print(
        f"2. Har o‘yinda shu 100 ta savoldan tasodifiy {STANDART_SAVOL_SONI} tasi chiqadi."
    )
    print(
        f"3. Har bir to‘g‘ri javob uchun {HAR_SAVOL_BALLI} ball beriladi "
        f"(maksimal {STANDART_SAVOL_SONI * HAR_SAVOL_BALLI} ball)."
    )
    print("4. Har o‘yin boshlanishida ham savollar, ham 4 ta variant")
    print("   tartibi tasodifiy aralashtiriladi.")
    print("5. Javob berish uchun A, B, C, D (yoki 1, 2, 3, 4) kiriting.")
    print("6. O‘yinni muddatidan oldin yakunlash uchun 'chiqish' yoki 'q' yozing.")
    print("7. Barcha natijalar rekordlar.json faylida saqlanadi va o‘chirilmaydi.")
    chiziq_chiqarish()


def oyinni_boshlash(savol_soni: int = STANDART_SAVOL_SONI) -> None:
    """Har safar 10 ta savoldan (10 balldan) iborat viktorinani ishga tushiradi."""
    chiziq_chiqarish()
    ism = input("Ismingizni kiriting [O'yinchi]: ").strip() or "O'yinchi"

    savollar = savollarni_tayyorlash(soni=savol_soni)
    jami_savol = len(savollar)
    maksimal_ball = jami_savol * HAR_SAVOL_BALLI
    ball = 0
    togri_soni = 0
    ishlangan_savollar = 0
    eng_uzun_seriya = 0
    joriy_seriya = 0

    print(
        f"\nOmad, {ism}! 100 ta savoldan {jami_savol} tasi va variantlar aralashtirildi."
    )
    print(
        f"Har bir to‘g‘ri javob — {HAR_SAVOL_BALLI} ball (jami {maksimal_ball} ball)."
    )
    print("Javob uchun A/B/C/D yoki 1/2/3/4 kiriting (chiqish uchun 'q').\n")

    boshlanish_vaqti = time.monotonic()
    erta_tugatildi = False

    for indeks, savol_bandi in enumerate(savollar, start=1):
        chiziq_chiqarish("-")
        print(
            f"Savol {indeks}/{jami_savol}  |  Mavzu: {savol_bandi['mavzu']}  |  +{HAR_SAVOL_BALLI} ball"
        )
        print(savol_bandi["savol"])
        for harf, variant in zip(HARFLAR, savol_bandi["variantlar"]):
            print(f"  {harf}) {variant}")

        while True:
            javob = input("Javobingiz (A/B/C/D): ").strip()
            if javob.lower() in {"q", "chiqish", "exit"}:
                erta_tugatildi = True
                break

            togrimi, tanlangan_harf = javobni_tekshirish(savol_bandi, javob)
            if tanlangan_harf is None:
                print("Noto‘g‘ri kiritish! Iltimos A, B, C, D (yoki 1-4) kiriting.")
                continue

            ishlangan_savollar += 1
            joriy_maksimal = ishlangan_savollar * HAR_SAVOL_BALLI
            if togrimi:
                togri_soni += 1
                ball += HAR_SAVOL_BALLI
                joriy_seriya += 1
                print(random.choice(MAQTOVLAR))
                eng_uzun_seriya = max(eng_uzun_seriya, joriy_seriya)
                print(
                    f"To‘g‘ri! +{HAR_SAVOL_BALLI} ball  |  "
                    f"Joriy hisob: {ball}/{joriy_maksimal} ball ({togri_soni}/{ishlangan_savollar})"
                )
            else:
                joriy_seriya = 0
                print(
                    f"Noto‘g‘ri! To‘g‘ri javob: {savol_bandi['togri_harf']}) "
                    f"{savol_bandi['togri_javob']}  |  Hisob: {ball}/{joriy_maksimal} ball"
                )
            break

        if erta_tugatildi:
            print("\nO‘yin foydalanuvchi tomonidan to‘xtatildi.")
            break

    sarflangan_vaqt = time.monotonic() - boshlanish_vaqti

    if ishlangan_savollar == 0:
        print("Birorta ham savolga javob berilmadi, rekord saqlanmadi.")
        return

    yakuniy_savol_soni = jami_savol if not erta_tugatildi else ishlangan_savollar
    yakuniy_maksimal_ball = yakuniy_savol_soni * HAR_SAVOL_BALLI
    foiz = round((ball / yakuniy_maksimal_ball) * 100, 1)

    chiziq_chiqarish()
    print("                   O‘YIN YAKUNLANDI")
    chiziq_chiqarish()
    print(f"O‘yinchi:          {ism}")
    print(f"To‘g‘ri javoblar:  {togri_soni} / {yakuniy_savol_soni}")
    print(f"To‘plangan ball:   {ball} / {yakuniy_maksimal_ball}")
    print(f"Natija:            {foiz}%")
    print(f"Eng uzun seriya:   {eng_uzun_seriya} ta ketma-ket to‘g‘ri")
    print(f"Sarflangan vaqt:   {vaqtni_formatlash(sarflangan_vaqt)}")
    print(f"Baho:              {daraja_aniqlash(foiz)}")

    try:
        saqlangan = rekord_qoshish(
            ism=ism,
            ball=ball,
            jami=yakuniy_maksimal_ball,
            sarflangan_vaqt=sarflangan_vaqt,
            togri_javoblar=togri_soni,
            savollar_soni=yakuniy_savol_soni,
        )
        print(
            f"\nRekord '{REKORDLAR_FAYLI.name}' fayliga saqlandi "
            f"({saqlangan['sana']})."
        )
    except ValueError as xato:
        print(f"\nRekordni saqlashda xatolik: {xato}")
    chiziq_chiqarish()


def asosiy_menyu() -> None:
    """Dasturning asosiy menyu siklini boshqaradi."""
    konsol_kodlashni_sozlash()
    savollar_bazasini_tekshirish()
    rekordlarni_tayyorlash()

    while True:
        print("\n" + "=" * 58)
        print("        100 SAVOLLI VIKTORINA O‘YINI")
        print("=" * 58)
        print(
            f"1. O‘yinni boshlash ({STANDART_SAVOL_SONI} ta savol, {HAR_SAVOL_BALLI} balldan)"
        )
        print("2. Rekordlarni ko‘rish")
        print("3. O‘yin qoidalari")
        print("0. Chiqish")
        print("=" * 58)

        tanlov = input("Bo‘limni tanlang (0-3): ").strip()
        if tanlov == "1":
            oyinni_boshlash()
        elif tanlov == "2":
            rekordlarni_korsatish()
        elif tanlov == "3":
            qoidalarni_korsatish()
        elif tanlov == "0":
            print("O‘yin yakunlandi. Xayr!")
            break
        else:
            print("Noto‘g‘ri tanlov! Iltimos 0 dan 3 gacha raqam kiriting.")


if __name__ == "__main__":
    try:
        asosiy_menyu()
    except KeyboardInterrupt:
        print("\nDastur to‘xtatildi. Xayr!")
