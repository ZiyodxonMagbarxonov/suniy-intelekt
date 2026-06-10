"""
Amaliy mashg'ulot - 5
Mavzu: Bilimlar bazasi. Bilimlarni ajratib olish usullari.
       Bilimlarni taqdim etish modellari (Freym, Produksion, Mantiqiy va Semantik).

Topshiriqlar:
1. Freym, produksion, mantiqiy va semantik bilimlarni tadbiq etishga misollar keltiring.
2. Masalaning matematik modelini tahlil qilib bering.
"""

# =====================================================================
# 1-TOPSHIRIQ: Bilimlarni taqdim etish modellari
# =====================================================================

print("=" * 70)
print("1-TOPSHIRIQ: Bilimlarni taqdim etish modellari")
print("=" * 70)


# --- 1.1 FREYM MODELI (Frame Model) ---
print("\n" + "-" * 50)
print("1.1 FREYM MODELI (Frame Model)")
print("-" * 50)

class Freym:
    """Freym - ma'lumotlar tuzilmasi bo'lib, xususiyatlar va atributlar to'plamini ifodalaydi"""
    
    def __init__(self, name, attributes):
        self.name = name
        self.attributes = attributes  # {xususiyat: qiymat}
    
    def get_attribute(self, key):
        return self.attributes.get(key, "Ma'lumot topilmadi")
    
    def set_attribute(self, key, value):
        self.attributes[key] = value
    
    def display(self):
        print(f"\n  Freym: {self.name}")
        print(f"  {'Xususiyat':<20} {'Qiymat':<30}")
        print(f"  {'-'*50}")
        for key, value in self.attributes.items():
            print(f"  {key:<20} {str(value):<30}")

# Talaba freymi
talaba_freym = Freym("Talaba", {
    "Ism": "Alisher Karimov",
    "Yosh": 20,
    "Fakultet": "Axborot texnologiyalari",
    "Kurs": 3,
    "GPA": 3.8,
    "Til": "O'zbek, Ingliz, Rus"
})

# O'qituvchi freymi
oqituvchi_freym = Freym("O'qituvchi", {
    "Ism": "Sardor Rahimov",
    "Yosh": 35,
    "Lavozim": "Dotsent",
    "Kafedra": "Sun'iy intellekt",
    "Tajriba_yil": 10,
    "Ilmiy_daraja": "PhD"
})

# Mashina freymi
mashina_freym = Freym("Avtomobil", {
    "Marka": "Toyota",
    "Model": "Camry",
    "Yil": 2023,
    "Rang": "Oq",
    "Dvigatel": "2.5L",
    "Narx_USD": 32000
})

print("\nFreym modeli misollari:")
talaba_freym.display()
oqituvchi_freym.display()
mashina_freym.display()

# Freymdan ma'lumot olish
print(f"\n  Talabaning GPA si: {talaba_freym.get_attribute('GPA')}")
print(f"  Mashinaning narxi: {mashina_freym.get_attribute('Narx_USD')} USD")


# --- 1.2 PRODUKSION MODELI (Production Model) ---
print("\n\n" + "-" * 50)
print("1.2 PRODUKSION MODELI (Production Model)")
print("-" * 50)

class ProduksionModel:
    """Produksion model - 'AGAR ... U HOLDA ...' qoidalari asosida ishlaydi"""
    
    def __init__(self):
        self.rules = []
    
    def add_rule(self, condition_name, condition_func, action):
        """Yangi qoida qo'shish"""
        self.rules.append({
            'name': condition_name,
            'condition': condition_func,
            'action': action
        })
    
    def evaluate(self, facts):
        """Barcha qoidalarni tekshirish"""
        results = []
        for rule in self.rules:
            if rule['condition'](facts):
                results.append(f"  QOIDA: {rule['name']}")
                results.append(f"  NATIJA: {rule['action']}")
                results.append("")
        return results

# Tibbiy diagnostika produksion modeli
tibbiy_model = ProduksionModel()

tibbiy_model.add_rule(
    "Gripp tekshirish",
    lambda f: f.get('harorat', 0) > 38 and f.get('bosh_ogriq', False),
    "Bemorda gripp bo'lishi mumkin. Shifokorga murojaat qiling."
)
tibbiy_model.add_rule(
    "Allergiya tekshirish",
    lambda f: f.get('teri_toshmasi', False) and f.get('qichishish', False),
    "Bemorda allergiya bo'lishi mumkin. Allergolog ko'rigiga yuboring."
)
tibbiy_model.add_rule(
    "Yuqori qon bosimi",
    lambda f: f.get('qon_bosimi_yuqori', 0) > 140,
    "Yuqori qon bosimi aniqlandi. Kardiologga murojaat tavsiya etiladi."
)
tibbiy_model.add_rule(
    "Sog'lom holat",
    lambda f: f.get('harorat', 0) <= 37 and f.get('qon_bosimi_yuqori', 0) <= 120,
    "Bemor sog'lom holatda. Profilaktik tekshiruvni davom ettiring."
)

# Bemor ma'lumotlari
bemor1 = {
    'harorat': 39.2,
    'bosh_ogriq': True,
    'teri_toshmasi': False,
    'qichishish': False,
    'qon_bosimi_yuqori': 130
}

bemor2 = {
    'harorat': 36.6,
    'bosh_ogriq': False,
    'teri_toshmasi': True,
    'qichishish': True,
    'qon_bosimi_yuqori': 150
}

print("\nBemor 1 (Harorat: 39.2, Bosh og'riq: Ha):")
results = tibbiy_model.evaluate(bemor1)
for r in results:
    print(r)

print("Bemor 2 (Teri toshmasi: Ha, Qichishish: Ha, Qon bosimi: 150):")
results = tibbiy_model.evaluate(bemor2)
for r in results:
    print(r)


# --- 1.3 MANTIQIY MODEL (Logical Model) ---
print("\n" + "-" * 50)
print("1.3 MANTIQIY MODEL (Logical Model)")
print("-" * 50)

class MantiqiyModel:
    """Mantiqiy model - faktlar va qoidalar asosida xulosalar chiqarish"""
    
    def __init__(self):
        self.facts = set()
    
    def add_fact(self, fact):
        self.facts.add(fact)
    
    def check_fact(self, fact):
        return fact in self.facts
    
    def AND(self, fact1, fact2):
        """Mantiqiy VA operatsiyasi"""
        return self.check_fact(fact1) and self.check_fact(fact2)
    
    def OR(self, fact1, fact2):
        """Mantiqiy YOKI operatsiyasi"""
        return self.check_fact(fact1) or self.check_fact(fact2)
    
    def NOT(self, fact):
        """Mantiqiy EMAS operatsiyasi"""
        return not self.check_fact(fact)
    
    def IMPLIES(self, premise, conclusion):
        """Mantiqiy AGAR...UNDA operatsiyasi (implikatsiya)"""
        if self.check_fact(premise):
            self.add_fact(conclusion)
            return True
        return False

# Mantiqiy model yaratish
mantiq = MantiqiyModel()

# Faktlar qo'shish
mantiq.add_fact("talaba")
mantiq.add_fact("matematika_biladi")
mantiq.add_fact("dasturlash_biladi")
mantiq.add_fact("mehnatsevar")

print("\nMavjud faktlar:", mantiq.facts)

# Mantiqiy tekshiruvlar
print(f"\n  talaba VA matematika_biladi = {mantiq.AND('talaba', 'matematika_biladi')}")
print(f"  talaba VA shifokor = {mantiq.AND('talaba', 'shifokor')}")
print(f"  talaba YOKI shifokor = {mantiq.OR('talaba', 'shifokor')}")
print(f"  EMAS shifokor = {mantiq.NOT('shifokor')}")

# Implikatsiya (xulosalar chiqarish)
print("\n  Mantiqiy xulosalar:")
result = mantiq.IMPLIES("matematika_biladi", "analitik_fikrlash")
print(f"  AGAR matematika_biladi UNDA analitik_fikrlash -> {result}")

result = mantiq.IMPLIES("dasturlash_biladi", "texnologiya_mutaxassisi")
print(f"  AGAR dasturlash_biladi UNDA texnologiya_mutaxassisi -> {result}")

result = mantiq.IMPLIES("shifokor", "tibbiyot_biladi")
print(f"  AGAR shifokor UNDA tibbiyot_biladi -> {result}")

print(f"\n  Yangilangan faktlar: {mantiq.facts}")


# --- 1.4 SEMANTIK MODEL (Semantic Model) ---
print("\n\n" + "-" * 50)
print("1.4 SEMANTIK MODEL (Semantic Model)")
print("-" * 50)

class SemantikTarmoq:
    """Semantik tarmoq - tushunchalar o'rtasidagi munosabatlarni ifodalaydi"""
    
    def __init__(self):
        self.nodes = {}  # {node: {munosabat: [bog'langan_nodelar]}}
    
    def add_node(self, node):
        if node not in self.nodes:
            self.nodes[node] = {}
    
    def add_relation(self, node1, relation, node2):
        """Ikki tushuncha o'rtasida munosabat qo'shish"""
        self.add_node(node1)
        self.add_node(node2)
        if relation not in self.nodes[node1]:
            self.nodes[node1][relation] = []
        self.nodes[node1][relation].append(node2)
    
    def get_relations(self, node):
        """Tushunchaning barcha munosabatlarini olish"""
        return self.nodes.get(node, {})
    
    def find_by_relation(self, relation, target):
        """Ma'lum munosabat bo'yicha qidirish"""
        results = []
        for node, relations in self.nodes.items():
            if relation in relations and target in relations[relation]:
                results.append(node)
        return results
    
    def display(self):
        print("\n  Semantik tarmoq tuzilmasi:")
        for node, relations in self.nodes.items():
            for rel, targets in relations.items():
                for t in targets:
                    print(f"    [{node}] --({rel})--> [{t}]")

# Semantik tarmoq yaratish
tarmoq = SemantikTarmoq()

# Hayvonlar klasifikatsiyasi
tarmoq.add_relation("It", "TURI", "Hayvon")
tarmoq.add_relation("Mushuk", "TURI", "Hayvon")
tarmoq.add_relation("Hayvon", "TURI", "Tirik_mavjudot")
tarmoq.add_relation("It", "XUSUSIYATI", "Sadoqatli")
tarmoq.add_relation("Mushuk", "XUSUSIYATI", "Mustaqil")
tarmoq.add_relation("It", "OVQATI", "Go'sht")
tarmoq.add_relation("Mushuk", "OVQATI", "Baliq")

# Dasturlash tillari
tarmoq.add_relation("Python", "TURI", "Dasturlash_tili")
tarmoq.add_relation("Java", "TURI", "Dasturlash_tili")
tarmoq.add_relation("Python", "QOLLANILADI", "Sun'iy_intellekt")
tarmoq.add_relation("Python", "QOLLANILADI", "Ma'lumotlar_tahlili")
tarmoq.add_relation("Java", "QOLLANILADI", "Veb_dasturlash")

tarmoq.display()

# Qidiruv
print(f"\n  Itning munosabatlari: {tarmoq.get_relations('It')}")
print(f"  Hayvon turiga kiruvchilar: {tarmoq.find_by_relation('TURI', 'Hayvon')}")
print(f"  Dasturlash tillariga kiruvchilar: {tarmoq.find_by_relation('TURI', 'Dasturlash_tili')}")


# =====================================================================
# 2-TOPSHIRIQ: Masalaning matematik modeli
# =====================================================================

print("\n\n" + "=" * 70)
print("2-TOPSHIRIQ: Masalaning matematik modelini tahlil qilish")
print("=" * 70)

print("""
MASALA: Talabaning o'zlashtirish ballini bashorat qilish

Matematik model:
  Ball = w1 * Davomat + w2 * Uy_vazifa + w3 * Imtihon + b

  Bu yerda:
  - Ball     : yakuniy o'zlashtirish bali (0-100)
  - Davomat  : darsga qatnashish foizi (0-100)
  - Uy_vazifa: uy vazifalarini bajarish foizi (0-100) 
  - Imtihon  : imtihon natijasi (0-100)
  - w1, w2, w3: vazn koeffitsientlari
  - b        : doimiy qiymat (bias)
  
Koeffitsientlar (masalan):
  w1 = 0.2 (davomat 20% ta'sir qiladi)
  w2 = 0.3 (uy vazifa 30% ta'sir qiladi)
  w3 = 0.5 (imtihon 50% ta'sir qiladi)
  b  = 0   (doimiy qiymat)
""")

# Matematik modelni dasturda ifodalash
def talaba_ball_modeli(davomat, uy_vazifa, imtihon, w1=0.2, w2=0.3, w3=0.5, b=0):
    """Talabaning yakuniy ballini hisoblash"""
    ball = w1 * davomat + w2 * uy_vazifa + w3 * imtihon + b
    return round(ball, 2)

# Talabalar ma'lumotlari
talabalar = [
    {"Ism": "Alisher", "Davomat": 95, "Uy_vazifa": 85, "Imtihon": 90},
    {"Ism": "Bobur",   "Davomat": 70, "Uy_vazifa": 60, "Imtihon": 75},
    {"Ism": "Charos",  "Davomat": 100, "Uy_vazifa": 95, "Imtihon": 88},
    {"Ism": "Dilshod", "Davomat": 50, "Uy_vazifa": 40, "Imtihon": 55},
    {"Ism": "Eldor",   "Davomat": 85, "Uy_vazifa": 90, "Imtihon": 92},
]

print(f"{'Ism':<12} {'Davomat':<10} {'Uy_vazifa':<12} {'Imtihon':<10} {'Yakuniy_ball':<15} {'Baho':<8}")
print("-" * 67)

for t in talabalar:
    ball = talaba_ball_modeli(t['Davomat'], t['Uy_vazifa'], t['Imtihon'])
    if ball >= 86:
        baho = "A'lo"
    elif ball >= 71:
        baho = "Yaxshi"
    elif ball >= 56:
        baho = "Qoniqarli"
    else:
        baho = "Qoniqarsiz"
    
    print(f"{t['Ism']:<12} {t['Davomat']:<10} {t['Uy_vazifa']:<12} {t['Imtihon']:<10} {ball:<15} {baho:<8}")


print("\n" + "=" * 70)
print("XULOSA:")
print("- Freym modeli: ob'ektlarni xususiyatlari bilan tasvirlaydi")
print("- Produksion modeli: AGAR-UNDA qoidalari asosida ishlaydi")
print("- Mantiqiy modeli: VA, YOKI, EMAS operatsiyalari bilan xulosa chiqaradi")
print("- Semantik modeli: tushunchalar o'rtasidagi munosabatlarni ifodalaydi")
print("- Matematik model: o'zgaruvchilar va koeffitsientlar asosida bashorat qiladi")
print("=" * 70)
