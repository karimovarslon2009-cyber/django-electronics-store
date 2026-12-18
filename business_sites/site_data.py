"""Elektronika do‘koni: boshlang‘ich matn, katalog va savol-javoblar.

Admin panelda profil, katalog yoki savollar kiritilsa, saytda o‘shalar ko‘rinadi.
Narxlar namuna sifatida berilgan: ishga tushirishdan oldin haqiqiysiga almashtiring.
"""

# items: (nomi, tavsifi, narxi, bo‘limi, qisqa ma’lumot)   faq: (savol, javob)
SITE = {'slug': 'electronics-store',
 'title': 'Elektronika do‘koni',
 'category': 'Telefon, noutbuk va aksessuarlar',
 'color': '#2f5bff',
 'hero': 'Nima uchun kerakligini ayting, qaysi biri yetarli ekanini aytamiz',
 'description': 'Smartfonlar, noutbuklar va aksessuarlar rasmiy kafolat bilan. Ortiqcha xususiyatga pul to‘lamaysiz.',
 'phone': '+998 90 000 00 00',
 'address': 'Toshkent shahri',
 'hours': 'Har kuni, 10:00–21:00',
 'fonts': 'family=Red+Hat+Display:wght@500;700;900&family=Red+Hat+Text:wght@400;500;600',
 'payments': True,
 'has_script': False,
 'labels': {'catalog': 'Katalog',
            'cta': 'Buyurtma berish',
            'item': 'Buyurtma',
            'contact': 'Buyurtma yoki maslahat',
            'contact_text': 'Qurilma nomini yoki vazifasini yozing. Mutaxassis mos variantlarni taklif qiladi.',
            'catalog_text': 'Narxlar bugungi kun uchun. Mavjudlik va rangni buyurtmada tekshiramiz.',
            'details': 'Qaysi qurilma?',
            'submit': 'So‘rovni yuborish',
            'faq': 'Ko‘p so‘raladigan savollar',
            'visit': 'Do‘konda ushlab ko‘ring',
            'visit_text': 'Namunalar yoqilgan holda turadi. Eski qurilmangizni ham baholab beramiz.',
            'search': 'Smartfon, noutbuk, quloqchin...',
            'note': ''},
 'items': [('O‘rta sinf smartfon', '6,6 dyuym ekran, kuchli batareya, 2 kun ishlaydi.', '3 200 000 so‘m', 'Smartfonlar', '8 GB, 128 GB'),
           ('Flagman smartfon', 'Kechki suratga olish uchun kuchli kamera.', '9 800 000 so‘m', 'Smartfonlar', '12 GB, 256 GB'),
           ('O‘qish uchun noutbuk', 'Yengil, matn va brauzer uchun yetarli.', '6 500 000 so‘m', 'Noutbuklar', '8 GB, 512 GB SSD'),
           ('Ish noutbuki', 'Jadval, dizayn dasturlari va ko‘p oynalar uchun.', '9 900 000 so‘m', 'Noutbuklar', '16 GB, 512 GB SSD'),
           ('O‘yin noutbuki', 'Diskret grafika va 144 Hz ekran.', '15 500 000 so‘m', 'Noutbuklar', '16 GB, 1 TB SSD'),
           ('Simsiz quloqchin', 'Shovqinni so‘ndirish, 30 soat ishlash.', '650 000 so‘m', 'Aksessuarlar', 'Bluetooth 5.3'),
           ('Tez quvvatlagich', 'Telefon va noutbukni bitta kabel bilan.', '280 000 so‘m', 'Aksessuarlar', '65 W, USB-C')],
 'faq': [('Kafolat qancha?', 'Smartfon va noutbuklarga 12 oy rasmiy kafolat. Kafolat taloni qurilma bilan beriladi.'),
         ('Muddatli to‘lov bormi?', 'Ha, 3 dan 12 oygacha. Pasport bilan do‘konda rasmiylashtiriladi.'),
         ('Ma’lumotlarni yangi telefonga ko‘chirib berasizmi?', 'Ha, kontakt, rasm va ilovalarni xarid paytida bepul ko‘chirib beramiz.')]}
