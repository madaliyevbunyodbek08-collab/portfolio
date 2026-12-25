"""Rekordlarni JSON faylda xavfsiz saqlash va o'qish moduli."""

from __future__ import annotations

import json
import os
import shutil
import tempfile
from datetime import datetime
from pathlib import Path
from typing import Any

REKORDLAR_FAYLI = Path(__file__).resolve().parent / "rekordlar.json"


def _atomik_json_yozish(fayl_yoli: Path, malumot: list[dict[str, Any]]) -> None:
    """Ma'lumotni vaqtinchalik fayl orqali xavfsiz (atomik) tarzda yozadi."""
    fayl_yoli.parent.mkdir(parents=True, exist_ok=True)
    vaqtincha_yol: str | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=str(fayl_yoli.parent),
            prefix=".rekordlar_",
            suffix=".tmp",
            delete=False,
        ) as vaqtincha_fayl:
            vaqtincha_yol = vaqtincha_fayl.name
            json.dump(malumot, vaqtincha_fayl, ensure_ascii=False, indent=2)
            vaqtincha_fayl.write("\n")
            vaqtincha_fayl.flush()
            os.fsync(vaqtincha_fayl.fileno())
        os.replace(vaqtincha_yol, fayl_yoli)
    except Exception:
        if vaqtincha_yol and os.path.exists(vaqtincha_yol):
            os.remove(vaqtincha_yol)
        raise


def rekordlarni_tayyorlash(fayl_yoli: Path = REKORDLAR_FAYLI) -> None:
    """Agar rekordlar fayli mavjud bo'lmasa yaratadi, mavjudini esa o'zgartirmaydi."""
    if not fayl_yoli.exists():
        _atomik_json_yozish(fayl_yoli, [])


def rekordlarni_oqish(fayl_yoli: Path = REKORDLAR_FAYLI) -> list[dict[str, Any]]:
    """JSON fayldan barcha saqlangan rekordlarni o'qiydi."""
    if not fayl_yoli.exists():
        rekordlarni_tayyorlash(fayl_yoli)
        return []

    matn = fayl_yoli.read_text(encoding="utf-8").strip()
    if not matn:
        return []

    try:
        malumot = json.loads(matn)
    except json.JSONDecodeError as xato:
        zaxira_nom = (
            f"{fayl_yoli.name}.{datetime.now().strftime('%Y%m%d_%H%M%S')}.bak"
        )
        zaxira_yoli = fayl_yoli.with_name(zaxira_nom)
        shutil.copy2(fayl_yoli, zaxira_yoli)
        raise ValueError(
            f"Rekordlar fayli buzilgan, asl nusxa '{zaxira_yoli.name}' ga saqlandi."
        ) from xato

    if not isinstance(malumot, list):
        raise ValueError("Rekordlar JSON fayli ro'yxat (list) ko'rinishida bo'lishi kerak.")

    return malumot


def rekord_qoshish(
    ism: str,
    ball: int,
    jami: int,
    sarflangan_vaqt: float,
    togri_javoblar: int | None = None,
    savollar_soni: int | None = None,
    fayl_yoli: Path = REKORDLAR_FAYLI,
) -> dict[str, Any]:
    """Yangi rekordni mavjud rekordlar ro'yxatiga qo'shadi (eskilarini o'chirmaydi)."""
    rekordlar = rekordlarni_oqish(fayl_yoli)
    toza_ism = ism.strip() or "O'yinchi"
    foiz = round((ball / jami) * 100, 1) if jami > 0 else 0.0

    yangi_rekord: dict[str, Any] = {
        "ism": toza_ism,
        "ball": int(ball),
        "jami": int(jami),
        "foiz": foiz,
        "vaqt_soniya": round(max(0.0, float(sarflangan_vaqt)), 1),
        "sana": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    if togri_javoblar is not None:
        yangi_rekord["togri_javoblar"] = int(togri_javoblar)
    if savollar_soni is not None:
        yangi_rekord["savollar_soni"] = int(savollar_soni)

    rekordlar.append(yangi_rekord)
    _atomik_json_yozish(fayl_yoli, rekordlar)
    return yangi_rekord


def eng_yaxshi_rekordlar(
    rekordlar: list[dict[str, Any]],
    limit: int | None = None,
) -> list[dict[str, Any]]:
    """Rekordlarni eng yuqori natija bo'yicha saralab qaytaradi."""
    saralangan = sorted(
        rekordlar,
        key=lambda r: (
            -float(r.get("foiz", 0.0)),
            -int(r.get("ball", 0)),
            float(r.get("vaqt_soniya", float("inf"))),
            str(r.get("sana", "")),
        ),
    )
    if limit is not None and limit > 0:
        return saralangan[:limit]
    return saralangan
