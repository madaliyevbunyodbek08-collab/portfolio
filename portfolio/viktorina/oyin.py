"""100 savolli viktorina o'yinining mantiqi va savollar bazasi."""

from __future__ import annotations

import random
from typing import Any

HARFLAR: tuple[str, ...] = ("A", "B", "C", "D")
STANDART_SAVOL_SONI: int = 10
HAR_SAVOL_BALLI: int = 10

SAVOLLAR: tuple[dict[str, Any], ...] = (
    # --- 1. Geografiya (1-10) ---
    {
        "mavzu": "Geografiya",
        "savol": "O‘zbekiston Respublikasining poytaxti qaysi shahar?",
        "variantlar": ["Toshkent", "Samarqand", "Buxoro", "Namangan"],
        "togri_javob": "Toshkent",
    },
    {
        "mavzu": "Geografiya",
        "savol": "Dunyodagi eng katta okean qaysi?",
        "variantlar": ["Tinch okeani", "Atlantika okeani", "Hind okeani", "Shimoliy Muz okeani"],
        "togri_javob": "Tinch okeani",
    },
    {
        "mavzu": "Geografiya",
        "savol": "Yer yuzidagi eng baland tog‘ cho‘qqisi qaysi?",
        "variantlar": ["Everest (Jomolungma)", "K2 (Chogori)", "Kilimanjaro", "Elbrus"],
        "togri_javob": "Everest (Jomolungma)",
    },
    {
        "mavzu": "Geografiya",
        "savol": "Maydoni jihatidan dunyodagi eng katta davlat qaysi?",
        "variantlar": ["Rossiya", "Kanada", "Xitoy", "AQSh"],
        "togri_javob": "Rossiya",
    },
    {
        "mavzu": "Geografiya",
        "savol": "Afrikadagi eng uzun daryo qaysi?",
        "variantlar": ["Nil", "Kongo", "Zambezi", "Niger"],
        "togri_javob": "Nil",
    },
    {
        "mavzu": "Geografiya",
        "savol": "O‘zbekiston hududidan oqib o‘tadigan eng uzun daryo qaysi?",
        "variantlar": ["Sirdaryo", "Amudaryo", "Zarafshon", "Chirchiq"],
        "togri_javob": "Sirdaryo",
    },
    {
        "mavzu": "Geografiya",
        "savol": "Dunyodagi eng chuqur chuchuk suvli ko‘l qaysi?",
        "variantlar": ["Baykal", "Viktoriya", "Yuqori ko‘l", "Issiqko‘l"],
        "togri_javob": "Baykal",
    },
    {
        "mavzu": "Geografiya",
        "savol": "Yaponiya poytaxti qaysi shahar?",
        "variantlar": ["Tokio", "Osaka", "Kioto", "Yokohama"],
        "togri_javob": "Tokio",
    },
    {
        "mavzu": "Geografiya",
        "savol": "Sahroi Kabir cho‘li qaysi qit’ada joylashgan?",
        "variantlar": ["Afrika", "Osiyo", "Avstraliya", "Janubiy Amerika"],
        "togri_javob": "Afrika",
    },
    {
        "mavzu": "Geografiya",
        "savol": "Braziliya qaysi materikda joylashgan?",
        "variantlar": ["Janubiy Amerika", "Shimoliy Amerika", "Afrika", "Yevropa"],
        "togri_javob": "Janubiy Amerika",
    },

    # --- 2. Tarix (11-20) ---
    {
        "mavzu": "Tarix",
        "savol": "O‘zbekiston Respublikasi mustaqilligi qachon e’lon qilingan?",
        "variantlar": ["1991-yil 31-avgust", "1991-yil 8-dekabr", "1992-yil 2-mart", "1990-yil 20-iyun"],
        "togri_javob": "1991-yil 31-avgust",
    },
    {
        "mavzu": "Tarix",
        "savol": "O‘zbekiston Respublikasi Konstitutsiyasi qachon qabul qilingan?",
        "variantlar": ["1992-yil 8-dekabr", "1991-yil 1-sentabr", "1992-yil 18-noyabr", "1993-yil 1-yanvar"],
        "togri_javob": "1992-yil 8-dekabr",
    },
    {
        "mavzu": "Tarix",
        "savol": "Amir Temur qaysi yilda tavallud topgan?",
        "variantlar": ["1336-yil", "1345-yil", "1370-yil", "1405-yil"],
        "togri_javob": "1336-yil",
    },
    {
        "mavzu": "Tarix",
        "savol": "Mirzo Ulug‘bek observatoriyasi qaysi shaharda qurilgan?",
        "variantlar": ["Samarqand", "Buxoro", "Xiva", "Shahrisabz"],
        "togri_javob": "Samarqand",
    },
    {
        "mavzu": "Tarix",
        "savol": "Birinchi marta inson Oyga qaysi yilda qadam qo‘ygan?",
        "variantlar": ["1969-yil", "1961-yil", "1972-yil", "1957-yil"],
        "togri_javob": "1969-yil",
    },
    {
        "mavzu": "Tarix",
        "savol": "Koinotga uchgan birinchi inson kim?",
        "variantlar": ["Yuriy Gagarin", "Nil Armstrong", "Aleksey Leonov", "Jon Glenn"],
        "togri_javob": "Yuriy Gagarin",
    },
    {
        "mavzu": "Tarix",
        "savol": "Ikkinchi jahon urushi qaysi yilda yakunlangan?",
        "variantlar": ["1945-yil", "1941-yil", "1939-yil", "1948-yil"],
        "togri_javob": "1945-yil",
    },
    {
        "mavzu": "Tarix",
        "savol": "Buyuk Ipak yo‘li qadimda qaysi ikki mintaqani bog‘lagan?",
        "variantlar": ["Sharqiy Osiyo va O‘rta yer dengizi", "Shimoliy va Janubiy Amerika", "Avstraliya va Afrika", "Skandinaviya va Antarktida"],
        "togri_javob": "Sharqiy Osiyo va O‘rta yer dengizi",
    },
    {
        "mavzu": "Tarix",
        "savol": "Qadimgi Misr ehromlari asosan nima maqsadda qurilgan?",
        "variantlar": ["Fir’avnlar maqbarasi sifatida", "Kuzatuv minorasi sifatida", "Savdo bozori sifatida", "Suv ombori sifatida"],
        "togri_javob": "Fir’avnlar maqbarasi sifatida",
    },
    {
        "mavzu": "Tarix",
        "savol": "Birlashgan Millatlar Tashkiloti (BMT) qaysi yilda tashkil etilgan?",
        "variantlar": ["1945-yil", "1919-yil", "1955-yil", "1960-yil"],
        "togri_javob": "1945-yil",
    },

    # --- 3. Fizika va Astronomiya (21-30) ---
    {
        "mavzu": "Astronomiya",
        "savol": "Quyosh tizimidagi eng katta sayyora qaysi?",
        "variantlar": ["Yupiter", "Saturn", "Uran", "Neptun"],
        "togri_javob": "Yupiter",
    },
    {
        "mavzu": "Astronomiya",
        "savol": "Quyoshga eng yaqin sayyora qaysi?",
        "variantlar": ["Merkuriy", "Venera", "Yer", "Mars"],
        "togri_javob": "Merkuriy",
    },
    {
        "mavzu": "Astronomiya",
        "savol": "Qaysi sayyora «Qizil sayyora» nomi bilan mashhur?",
        "variantlar": ["Mars", "Venera", "Yupiter", "Merkuriy"],
        "togri_javob": "Mars",
    },
    {
        "mavzu": "Fizika",
        "savol": "Yorug‘likning vakuumdagi tezligi taxminan qanchaga teng?",
        "variantlar": ["300 000 km/s", "150 000 km/s", "30 000 km/s", "3 000 km/s"],
        "togri_javob": "300 000 km/s",
    },
    {
        "mavzu": "Fizika",
        "savol": "Elektr tokining kuchi qaysi birlikda o‘lchanadi?",
        "variantlar": ["Amper", "Volt", "Om", "Vatt"],
        "togri_javob": "Amper",
    },
    {
        "mavzu": "Fizika",
        "savol": "Kuchlanish qaysi birlikda o‘lchanadi?",
        "variantlar": ["Volt", "Amper", "Joul", "Nyuton"],
        "togri_javob": "Volt",
    },
    {
        "mavzu": "Fizika",
        "savol": "Kuchning Xalqaro birliklar tizimidagi (SI) birligi qaysi?",
        "variantlar": ["Nyuton", "Vatt", "Paskal", "Gerts"],
        "togri_javob": "Nyuton",
    },
    {
        "mavzu": "Fizika",
        "savol": "Tovush to‘lqinlari qaysi muhitda tarqala olmaydi?",
        "variantlar": ["Vakuumda", "Havoda", "Suvda", "Po‘latda"],
        "togri_javob": "Vakuumda",
    },
    {
        "mavzu": "Fizika",
        "savol": "Butun olam tortishish qonunini kim kashf etgan?",
        "variantlar": ["Isaak Nyuton", "Albert Eynshteyn", "Galileo Galiley", "Nikola Tesla"],
        "togri_javob": "Isaak Nyuton",
    },
    {
        "mavzu": "Astronomiya",
        "savol": "Yer Quyosh atrofini bir marta to‘liq aylanib chiqishi uchun taxminan necha kun ketadi?",
        "variantlar": ["365 kun", "30 kun", "180 kun", "730 kun"],
        "togri_javob": "365 kun",
    },

    # --- 4. Kimyo va Biologiya (31-40) ---
    {
        "mavzu": "Kimyo",
        "savol": "Suv molekulasining kimyoviy formulasi qaysi?",
        "variantlar": ["H2O", "CO2", "NaCl", "O2"],
        "togri_javob": "H2O",
    },
    {
        "mavzu": "Kimyo",
        "savol": "Kislorodning kimyoviy belgisi qaysi?",
        "variantlar": ["O", "C", "H", "N"],
        "togri_javob": "O",
    },
    {
        "mavzu": "Kimyo",
        "savol": "Oltinning kimyoviy belgisi qaysi?",
        "variantlar": ["Au", "Ag", "Fe", "Cu"],
        "togri_javob": "Au",
    },
    {
        "mavzu": "Kimyo",
        "savol": "Davriy jadvalni yaratgan olim kim?",
        "variantlar": ["Dmitriy Mendeleyev", "Mixail Lomonosov", "Antuan Lavuazye", "Mariya Kyuri"],
        "togri_javob": "Dmitriy Mendeleyev",
    },
    {
        "mavzu": "Kimyo",
        "savol": "Osh tuzining kimyoviy formulasi qaysi?",
        "variantlar": ["NaCl", "KCl", "CaCO3", "HCl"],
        "togri_javob": "NaCl",
    },
    {
        "mavzu": "Biologiya",
        "savol": "O‘simliklarda fotosintez jarayoni asosan qaysi organoidda kechadi?",
        "variantlar": ["Xloroplastda", "Mitoxondriyada", "Ribosomada", "Yadroda"],
        "togri_javob": "Xloroplastda",
    },
    {
        "mavzu": "Biologiya",
        "savol": "Inson tanasidagi eng katta ichki a’zo qaysi?",
        "variantlar": ["Jigar", "Buyrak", "Yurak", "Oshqozon"],
        "togri_javob": "Jigar",
    },
    {
        "mavzu": "Biologiya",
        "savol": "Qon aylanish tizimida qonni tanaga haydaydigan asosiy a’zo qaysi?",
        "variantlar": ["Yurak", "O‘pka", "Taloq", "Miya"],
        "togri_javob": "Yurak",
    },
    {
        "mavzu": "Biologiya",
        "savol": "Katta yoshli sog‘lom insonda nechta tish bo‘ladi?",
        "variantlar": ["32 ta", "28 ta", "36 ta", "24 ta"],
        "togri_javob": "32 ta",
    },
    {
        "mavzu": "Biologiya",
        "savol": "Qaysi vitamin quyosh nuri ta’sirida terida sintezlanadi?",
        "variantlar": ["D vitamini", "C vitamini", "B12 vitamini", "K vitamini"],
        "togri_javob": "D vitamini",
    },

    # --- 5. Matematika va Mantiq (41-50) ---
    {
        "mavzu": "Matematika",
        "savol": "To‘g‘ri burchakli uchburchakning burchaklari yig‘indisi necha gradusga teng?",
        "variantlar": ["180 gradus", "90 gradus", "360 gradus", "270 gradus"],
        "togri_javob": "180 gradus",
    },
    {
        "mavzu": "Matematika",
        "savol": "Pi (π) sonining taqribiy qiymati nechaga teng?",
        "variantlar": ["3.14", "2.71", "1.61", "4.13"],
        "togri_javob": "3.14",
    },
    {
        "mavzu": "Matematika",
        "savol": "144 sonining kvadrat ildizi nechaga teng?",
        "variantlar": ["12", "14", "11", "16"],
        "togri_javob": "12",
    },
    {
        "mavzu": "Matematika",
        "savol": "Eng kichik tub son qaysi?",
        "variantlar": ["2", "1", "3", "0"],
        "togri_javob": "2",
    },
    {
        "mavzu": "Matematika",
        "savol": "7 ning kubi (7³) nechaga teng?",
        "variantlar": ["343", "49", "243", "512"],
        "togri_javob": "343",
    },
    {
        "mavzu": "Matematika",
        "savol": "Bir soatda necha soniya bor?",
        "variantlar": ["3600", "600", "1800", "7200"],
        "togri_javob": "3600",
    },
    {
        "mavzu": "Matematika",
        "savol": "200 sonining 15 foizi nechaga teng?",
        "variantlar": ["30", "15", "25", "45"],
        "togri_javob": "30",
    },
    {
        "mavzu": "Matematika",
        "savol": "Kvadratning tomoni 9 sm bo‘lsa, uning yuzi qancha bo‘ladi?",
        "variantlar": ["81 kv.sm", "36 kv.sm", "18 kv.sm", "72 kv.sm"],
        "togri_javob": "81 kv.sm",
    },
    {
        "mavzu": "Matematika",
        "savol": "«Al-jabr val-muqobala» asari muallifi bo‘lgan buyuk alloma kim?",
        "variantlar": ["Muhammad al-Xorazmiy", "Ahmad al-Farg‘oniy", "Abu Rayhon Beruniy", "Ibn Sino"],
        "togri_javob": "Muhammad al-Xorazmiy",
    },
    {
        "mavzu": "Matematika",
        "savol": "Ketma-ketlikni davom ettiring: 2, 4, 8, 16, 32, ...?",
        "variantlar": ["64", "48", "54", "72"],
        "togri_javob": "64",
    },

    # --- 6. Informatika va Texnologiya (51-60) ---
    {
        "mavzu": "Informatika",
        "savol": "Python dasturlash tilini kim yaratgan?",
        "variantlar": ["Gvido van Rossum", "Jeyms Gosling", "Dennis Ritchi", "Byorn Straustrup"],
        "togri_javob": "Gvido van Rossum",
    },
    {
        "mavzu": "Informatika",
        "savol": "1 bayt necha bitdan iborat?",
        "variantlar": ["8 bit", "4 bit", "16 bit", "32 bit"],
        "togri_javob": "8 bit",
    },
    {
        "mavzu": "Informatika",
        "savol": "Veb-sahifalarning tuzilishini belgilash uchun qaysi til ishlatiladi?",
        "variantlar": ["HTML", "SQL", "Python", "C++"],
        "togri_javob": "HTML",
    },
    {
        "mavzu": "Informatika",
        "savol": "JSON qisqartmasi nimani anglatadi?",
        "variantlar": [
            "JavaScript Object Notation",
            "Java System Output Network",
            "Joined Standard Open Node",
            "JavaScript Online Navigation",
        ],
        "togri_javob": "JavaScript Object Notation",
    },
    {
        "mavzu": "Informatika",
        "savol": "Ikkilik sanoq sistemasida qaysi raqamlardan foydalaniladi?",
        "variantlar": ["0 va 1", "1 va 2", "0 dan 7 gacha", "0 dan 9 gacha"],
        "togri_javob": "0 va 1",
    },
    {
        "mavzu": "Informatika",
        "savol": "Kompyuterning «miyasi» deb ataladigan asosiy qurilma qaysi?",
        "variantlar": ["Markaziy protsessor (CPU)", "Qattiq disk (HDD)", "Monitor", "Printer"],
        "togri_javob": "Markaziy protsessor (CPU)",
    },
    {
        "mavzu": "Informatika",
        "savol": "HTTP protokolining shifrlangan (xavfsiz) ko‘rinishi qaysi?",
        "variantlar": ["HTTPS", "FTP", "SMTP", "DNS"],
        "togri_javob": "HTTPS",
    },
    {
        "mavzu": "Informatika",
        "savol": "Python’da funksiyani e’lon qilish uchun qaysi kalit so‘z ishlatiladi?",
        "variantlar": ["def", "func", "function", "lambda_def"],
        "togri_javob": "def",
    },
    {
        "mavzu": "Informatika",
        "savol": "Git versiya nazorati tizimining muallifi kim?",
        "variantlar": ["Linus Torvalds", "Bill Geyts", "Stiv Jobs", "Tim Berners-Li"],
        "togri_javob": "Linus Torvalds",
    },
    {
        "mavzu": "Informatika",
        "savol": "Butunjahon o‘rgimchak to‘ri (WWW) asoschisi kim?",
        "variantlar": ["Tim Berners-Li", "Alan Tyuring", "Vint Serf", "Larri Peyj"],
        "togri_javob": "Tim Berners-Li",
    },

    # --- 7. Adabiyot va Tilshunoslik (61-70) ---
    {
        "mavzu": "Adabiyot",
        "savol": "«Xamsa» asarining muallifi bo‘lgan buyuk o‘zbek shoiri kim?",
        "variantlar": ["Alisher Navoiy", "Zahiriddin Muhammad Bobur", "Lutfiy", "Mashrab"],
        "togri_javob": "Alisher Navoiy",
    },
    {
        "mavzu": "Adabiyot",
        "savol": "«Boburnoma» asarini kim yozgan?",
        "variantlar": ["Zahiriddin Muhammad Bobur", "Alisher Navoiy", "Mirzo Ulug‘bek", "Ogahiy"],
        "togri_javob": "Zahiriddin Muhammad Bobur",
    },
    {
        "mavzu": "Adabiyot",
        "savol": "«O‘tkan kunlar» romanining muallifi kim?",
        "variantlar": ["Abdulla Qodiriy", "Cho‘lpon", "Oybek", "Abdulla Qahhor"],
        "togri_javob": "Abdulla Qodiriy",
    },
    {
        "mavzu": "Adabiyot",
        "savol": "«Kecha va kunduz» romanini kim yozgan?",
        "variantlar": ["Abdulhamid Cho‘lpon", "G‘afur G‘ulom", "Hamid Olimjon", "Usmon Nosir"],
        "togri_javob": "Abdulhamid Cho‘lpon",
    },
    {
        "mavzu": "Adabiyot",
        "savol": "«Shum bola» qissasining muallifi kim?",
        "variantlar": ["G‘afur G‘ulom", "Xudoyberdi To‘xtaboyev", "Said Ahmad", "O‘tkir Hoshimov"],
        "togri_javob": "G‘afur G‘ulom",
    },
    {
        "mavzu": "Adabiyot",
        "savol": "«Sariq devni minib» asarini kim yozgan?",
        "variantlar": ["Xudoyberdi To‘xtaboyev", "Tohir Malik", "Erkin Vohidov", "Abdulla Oripov"],
        "togri_javob": "Xudoyberdi To‘xtaboyev",
    },
    {
        "mavzu": "Adabiyot",
        "savol": "«Dunyoning ishlari» qissasining muallifi kim?",
        "variantlar": ["O‘tkir Hoshimov", "Pirimqul Qodirov", "Odil Yoqubov", "Tog‘ay Murod"],
        "togri_javob": "O‘tkir Hoshimov",
    },
    {
        "mavzu": "Adabiyot",
        "savol": "O‘zbekiston Davlat madhiyasi matnining muallifi kim?",
        "variantlar": ["Abdulla Oripov", "Erkin Vohidov", "Zulfiya", "Muhammad Yusuf"],
        "togri_javob": "Abdulla Oripov",
    },
    {
        "mavzu": "Adabiyot",
        "savol": "«Gamlet» tragediyasining muallifi kim?",
        "variantlar": ["Uilyam Shekspir", "Iogann Gyote", "Viktor Gyugo", "Lev Tolstoy"],
        "togri_javob": "Uilyam Shekspir",
    },
    {
        "mavzu": "Tilshunoslik",
        "savol": "Lotin yozuviga asoslangan amaldagi o‘zbek alifbosida nechta harf va harflar birikmasi (jami birlik) bor?",
        "variantlar": ["29 ta", "33 ta", "26 ta", "35 ta"],
        "togri_javob": "29 ta",
    },

    # --- 8. Sport (71-80) ---
    {
        "mavzu": "Sport",
        "savol": "Futbol o‘yinida bir jamoa tarkibida maydonda nechta o‘yinchi bo‘ladi?",
        "variantlar": ["11 ta", "9 ta", "10 ta", "12 ta"],
        "togri_javob": "11 ta",
    },
    {
        "mavzu": "Sport",
        "savol": "Yozgi Olimpiada o‘yinlari necha yilda bir marta o‘tkaziladi?",
        "variantlar": ["4 yilda bir marta", "2 yilda bir marta", "3 yilda bir marta", "5 yilda bir marta"],
        "togri_javob": "4 yilda bir marta",
    },
    {
        "mavzu": "Sport",
        "savol": "Shaxmat taxtasida jami nechta katak bor?",
        "variantlar": ["64 ta", "32 ta", "81 ta", "100 ta"],
        "togri_javob": "64 ta",
    },
    {
        "mavzu": "Sport",
        "savol": "Basketbol o‘yinida maydonda bir jamoadan bir vaqtda nechta o‘yinchi o‘ynaydi?",
        "variantlar": ["5 ta", "6 ta", "7 ta", "11 ta"],
        "togri_javob": "5 ta",
    },
    {
        "mavzu": "Sport",
        "savol": "Shaxmat o‘yinida qaysi dona faqat «G» (L) harfi shaklida yuradi?",
        "variantlar": ["Ot", "Fil", "Ruh", "Farzin"],
        "togri_javob": "Ot",
    },
    {
        "mavzu": "Sport",
        "savol": "O‘zbekistonlik shaxmatchi Nodirbek Abdusattorov 2021-yilda qaysi yo‘nalishda jahon chempioni bo‘lgan?",
        "variantlar": ["Rapid (tezkor shaxmat)", "Blits", "Klassik shaxmat", "Shashka"],
        "togri_javob": "Rapid (tezkor shaxmat)",
    },
    {
        "mavzu": "Sport",
        "savol": "Marafon yugurish masofasi rasman qanchaga teng?",
        "variantlar": ["42 km 195 m", "21 km 100 m", "50 km", "30 km"],
        "togri_javob": "42 km 195 m",
    },
    {
        "mavzu": "Sport",
        "savol": "Voleybol o‘yinida bir jamoada maydonda nechta o‘yinchi bo‘ladi?",
        "variantlar": ["6 ta", "5 ta", "7 ta", "8 ta"],
        "togri_javob": "6 ta",
    },
    {
        "mavzu": "Sport",
        "savol": "Olimpiada halqalari nechta rangli halqadan iborat?",
        "variantlar": ["5 ta", "4 ta", "6 ta", "7 ta"],
        "togri_javob": "5 ta",
    },
    {
        "mavzu": "Sport",
        "savol": "Tennis o‘yinida to‘pni urish uchun qaysi anjomdan foydalaniladi?",
        "variantlar": ["Raketka", "Bita", "Klyushka", "Kiy"],
        "togri_javob": "Raketka",
    },

    # --- 9. Madaniyat va San'at (81-90) ---
    {
        "mavzu": "San'at",
        "savol": "Mashhur «Mona Liza» kartinasining muallifi kim?",
        "variantlar": ["Leonardo da Vinchi", "Mikelanjelo", "Pablo Pikasso", "Vinsent van Gog"],
        "togri_javob": "Leonardo da Vinchi",
    },
    {
        "mavzu": "Madaniyat",
        "savol": "O‘zbekistonning qaysi shahrida mashhur Registon maydoni joylashgan?",
        "variantlar": ["Samarqand", "Xiva", "Buxoro", "Qo‘qon"],
        "togri_javob": "Samarqand",
    },
    {
        "mavzu": "Madaniyat",
        "savol": "Ichan-Qal’a me’moriy majmuasi qaysi shaharda joylashgan?",
        "variantlar": ["Xiva", "Termiz", "Andijon", "Qarshi"],
        "togri_javob": "Xiva",
    },
    {
        "mavzu": "Musiqa",
        "savol": "Klassik musiqa notasida nechta asosiy tovush (do, re, mi, fa, sol, lya, si) bor?",
        "variantlar": ["7 ta", "5 ta", "8 ta", "12 ta"],
        "togri_javob": "7 ta",
    },
    {
        "mavzu": "Musiqa",
        "savol": "O‘zbekiston Davlat madhiyasi musiqasining bastakori kim?",
        "variantlar": ["Mutal Burhonov", "Sulaymon Yudakov", "Muxtor Ashrafiy", "Tolibjon Sodiqov"],
        "togri_javob": "Mutal Burhonov",
    },
    {
        "mavzu": "Madaniyat",
        "savol": "O‘zbekistonda Navro‘z bayrami qaysi sanada nishonlanadi?",
        "variantlar": ["21-mart", "1-may", "9-may", "1-sentabr"],
        "togri_javob": "21-mart",
    },
    {
        "mavzu": "San'at",
        "savol": "Luvr muzeyi qaysi shaharda joylashgan?",
        "variantlar": ["Parij", "London", "Rim", "Madrid"],
        "togri_javob": "Parij",
    },
    {
        "mavzu": "San'at",
        "savol": "«Yulduzli tun» kartinasini qaysi rassom chizgan?",
        "variantlar": ["Vinsent van Gog", "Klod Mone", "Salvador Dali", "Rembrandt"],
        "togri_javob": "Vinsent van Gog",
    },
    {
        "mavzu": "Madaniyat",
        "savol": "«Shashmaqom» qaysi san’at turiga mansub?",
        "variantlar": ["An’anaviy mumtoz musiqa", "Haykaltaroshlik", "Rangtasvir", "Me’morchilik"],
        "togri_javob": "An’anaviy mumtoz musiqa",
    },
    {
        "mavzu": "San'at",
        "savol": "Kinematografiyada eng nufuzli mukofotlardan biri bo‘lgan «Oskar» mukofoti qaysi davlatda topshiriladi?",
        "variantlar": ["AQSh", "Fransiya", "Buyuk Britaniya", "Italiya"],
        "togri_javob": "AQSh",
    },

    # --- 10. Umumiy bilimlar va Tabiat (91-100) ---
    {
        "mavzu": "Tabiat",
        "savol": "Dunyodagi eng tez yuguradigan quruqlik hayvoni qaysi?",
        "variantlar": ["Gepard", "Sher", "Yo‘lbars", "Qoplon"],
        "togri_javob": "Gepard",
    },
    {
        "mavzu": "Tabiat",
        "savol": "Qaysi qush ucholmaydi, lekin juda tez suzadi va Antarktidada yashaydi?",
        "variantlar": ["Pingvin", "Tuyaqush", "Kivi", "Turna"],
        "togri_javob": "Pingvin",
    },
    {
        "mavzu": "Tabiat",
        "savol": "Yerdagi eng yirik sutemizuvchi hayvon qaysi?",
        "variantlar": ["Ko‘k kit", "Afrika fili", "Jirafa", "Oq ayiq"],
        "togri_javob": "Ko‘k kit",
    },
    {
        "mavzu": "Tabiat",
        "savol": "Asalarilar guldan nektar yig‘ib nimani hosil qiladi?",
        "variantlar": ["Asal", "Sariyog‘", "Sut", "Sharbat"],
        "togri_javob": "Asal",
    },
    {
        "mavzu": "Umumiy bilim",
        "savol": "Kamalakda nechta asosiy rang ajratiladi?",
        "variantlar": ["7 ta", "5 ta", "6 ta", "9 ta"],
        "togri_javob": "7 ta",
    },
    {
        "mavzu": "Umumiy bilim",
        "savol": "Bir kabisa yilida necha kun bo‘ladi?",
        "variantlar": ["366 kun", "365 kun", "364 kun", "360 kun"],
        "togri_javob": "366 kun",
    },
    {
        "mavzu": "Umumiy bilim",
        "savol": "Termometr yordamida nima o‘lchanadi?",
        "variantlar": ["Harorat", "Atmosfera bosimi", "Shamol tezligi", "Namlik"],
        "togri_javob": "Harorat",
    },
    {
        "mavzu": "Umumiy bilim",
        "savol": "Kompasning magnit mili qaysi tomonga yo‘naladi?",
        "variantlar": ["Shimol va Janubga", "Sharq va G‘arbga", "Faqat Sharqqa", "Faqat G‘arbga"],
        "togri_javob": "Shimol va Janubga",
    },
    {
        "mavzu": "Umumiy bilim",
        "savol": "O‘zbekiston Respublikasining milliy valyutasi nima?",
        "variantlar": ["So‘m", "Tanga", "Tenge", "Manat"],
        "togri_javob": "So‘m",
    },
    {
        "mavzu": "Umumiy bilim",
        "savol": "Yer atmosferasida hajm jihatidan eng ko‘p uchraydigan gaz qaysi?",
        "variantlar": ["Azot", "Kislorod", "Karbonat angidrid", "Argon"],
        "togri_javob": "Azot",
    },
)


def savollar_bazasini_tekshirish() -> int:
    """Savollar bazasidagi barcha shartlarni tekshiradi va jami sonini qaytaradi."""
    if len(SAVOLLAR) != 100:
        raise ValueError(f"Savollar soni 100 ta bo'lishi kerak, hozir: {len(SAVOLLAR)}")

    korilgan_savollar: set[str] = set()
    for indeks, band in enumerate(SAVOLLAR, start=1):
        savol_matni = band["savol"]
        variantlar = band["variantlar"]
        togri_javob = band["togri_javob"]

        if savol_matni in korilgan_savollar:
            raise ValueError(f"{indeks}-savol takrorlangan: {savol_matni}")
        korilgan_savollar.add(savol_matni)

        if len(variantlar) != 4 or len(set(variantlar)) != 4:
            raise ValueError(f"{indeks}-savolda 4 ta noyob variant bo'lishi kerak.")
        if togri_javob not in variantlar:
            raise ValueError(f"{indeks}-savolning to'g'ri javobi variantlar ichida yo'q.")

    return len(SAVOLLAR)


def savollarni_tayyorlash(
    soni: int | None = STANDART_SAVOL_SONI,
    tasodifiy: random.Random | None = None,
) -> list[dict[str, Any]]:
    """Har o'yin boshida 100 ta savoldan tasodifiy 10 tasini va 4 ta variantni aralashtirib beradi."""
    rng = tasodifiy if tasodifiy is not None else random
    jami_soni = len(SAVOLLAR)

    if soni is None:
        tanlanadigan_son = jami_soni
    else:
        if not 1 <= soni <= jami_soni:
            raise ValueError(f"Savollar soni 1 dan {jami_soni} gacha bo'lishi kerak.")
        tanlanadigan_son = soni

    # 1) Barcha savollar ro'yxatidan yangi nusxa olib, tartibini aralashtiramiz
    aralash_savollar = list(SAVOLLAR)
    rng.shuffle(aralash_savollar)
    tanlanganlar = aralash_savollar[:tanlanadigan_son]

    tayyor_savollar: list[dict[str, Any]] = []
    for band in tanlanganlar:
        # 2) Har bir savolning 4 ta variantini ham yangidan aralashtiramiz
        aralash_variantlar = list(band["variantlar"])
        rng.shuffle(aralash_variantlar)

        togri_indeks = aralash_variantlar.index(band["togri_javob"])
        tayyor_savollar.append(
            {
                "mavzu": band["mavzu"],
                "savol": band["savol"],
                "variantlar": aralash_variantlar,
                "togri_javob": band["togri_javob"],
                "togri_harf": HARFLAR[togri_indeks],
            }
        )

    return tayyor_savollar


def javobni_tekshirish(
    savol_malumoti: dict[str, Any],
    foydalanuvchi_javobi: str,
) -> tuple[bool, str | None]:
    """Foydalanuvchi javobini (A/B/C/D yoki 1/2/3/4) tekshiradi."""
    toza = foydalanuvchi_javobi.strip().upper()
    raqamdan_harfga = {"1": "A", "2": "B", "3": "C", "4": "D"}
    tanlangan_harf = raqamdan_harfga.get(toza, toza)

    if tanlangan_harf not in HARFLAR:
        return False, None

    togrimi = tanlangan_harf == savol_malumoti["togri_harf"]
    return togrimi, tanlangan_harf


def daraja_aniqlash(foiz: float) -> str:
    """To'plangan foizga qarab o'yinchi darajasini qaytaradi."""
    if foiz >= 90:
        return "A'lo! Bilimdon chempion"
    if foiz >= 75:
        return "Zo'r! Yuqori natija"
    if foiz >= 50:
        return "Yaxshi! Yana mashq qilsangiz bundan ham yaxshi bo'ladi"
    return "Boshlanishi yomon emas, qayta urinib ko'ring"


def vaqtni_formatlash(soniya: float) -> str:
    """Sarflangan vaqtni o'qishga qulay ko'rinishga keltiradi."""
    butun_soniya = max(0.0, soniya)
    daqiqa = int(butun_soniya // 60)
    qolgan_soniya = butun_soniya % 60
    if daqiqa > 0:
        return f"{daqiqa} daqiqa {qolgan_soniya:.1f} soniya"
    return f"{qolgan_soniya:.1f} soniya"
