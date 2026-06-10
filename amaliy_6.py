"""
Amaliy mashg'ulot - 6
Mavzu: Noravshan bilim modellari. Ekspert tizimlari.

Topshiriqlar:
1. Ixtiyoriy diagnostic masalasiga misol keltiring va masalasini tahlil qiling.
"""

# =====================================================================
# 1-TOPSHIRIQ: Avtomobil nosozliklarini diagnostika qilish ekspert tizimi
# =====================================================================

print("=" * 70)
print("EKSPERT TIZIMI: Avtomobil nosozliklarini diagnostika qilish")
print("=" * 70)


class AvtomobilEkspertTizimi:
    """
    Avtomobil nosozliklarini aniqlash uchun ekspert tizimi.
    Fuzzy (noravshan) mantiq elementlari bilan.
    """
    
    def __init__(self):
        # Bilimlar bazasi - simptomlar va mumkin bo'lgan nosozliklar
        self.knowledge_base = {
            "dvigatel_ishlamaydi": {
                "sabab": "Dvigatel bilan bog'liq nosozlik",
                "mumkin_muammolar": [
                    "Akkumulyator zaryadsizlangan",
                    "Starter ishlamayapti",
                    "Yoqilg'i tizimida muammo"
                ],
                "yechim": "Akkumulyator zaryadini tekshiring, starterni tekshiring, yoqilg'i mavjudligini tekshiring"
            },
            "g'alati_tovush": {
                "sabab": "Mexanik nosozlik",
                "mumkin_muammolar": [
                    "Tormoz kolodkalari yemrilgan",
                    "Podshipnik eskirgan",
                    "Kamar cho'zilgan"
                ],
                "yechim": "Tormoz tizimini, podshipniklarni va kamarlarni tekshiring"
            },
            "qizib_ketish": {
                "sabab": "Sovutish tizimi nosozligi",
                "mumkin_muammolar": [
                    "Antifriz yetarli emas",
                    "Termostat buzilgan",
                    "Radiator tiqilib qolgan",
                    "Ventilyator ishlamayapti"
                ],
                "yechim": "Antifriz darajasini tekshiring, termostatni almashtiring, radiatorni tozalang"
            },
            "tormoz_muammosi": {
                "sabab": "Tormoz tizimi nosozligi",
                "mumkin_muammolar": [
                    "Tormoz suyuqligi kam",
                    "Tormoz kolodkalari eskirgan",
                    "Tormoz diski deformatsiyalangan"
                ],
                "yechim": "Tormoz suyuqligini to'ldiring, kolodkalarni almashtiring, disklarni tekshiring"
            },
            "yoqilgi_sarf": {
                "sabab": "Yoqilg'i tizimi nosozligi",
                "mumkin_muammolar": [
                    "Havo filtri iflos",
                    "Injektor yomon ishlayapti",
                    "Shina bosimi past"
                ],
                "yechim": "Havo filtrini almashtiring, injektorlarni tozalang, shina bosimini tekshiring"
            },
            "elektr_muammo": {
                "sabab": "Elektr tizimi nosozligi",
                "mumkin_muammolar": [
                    "Generator ishlamayapti",
                    "Saqlagich (predoxranitel) kuygan",
                    "Simlar uzilib qolgan"
                ],
                "yechim": "Generatorni tekshiring, saqlagichlarni almashtiring, simlarni tekshiring"
            }
        }
        
        # Noravshan (fuzzy) holatlar
        self.severity_levels = {
            (0, 0.3): "Past darajadagi muammo - tez orada ta'mirlang",
            (0.3, 0.6): "O'rtacha darajadagi muammo - yaqin kunda ustaga olib boring",
            (0.6, 0.85): "Jiddiy muammo - DARHOL ustaga murojaat qiling!",
            (0.85, 1.0): "JUDA XAVFLI! - Mashinani HAYDAMANG, evakuator chaqiring!"
        }
    
    def diagnose(self, symptom):
        """Simptom asosida diagnostika"""
        result = self.knowledge_base.get(symptom)
        if result:
            return result
        return {"sabab": "Noma'lum", "mumkin_muammolar": ["Ma'lumot topilmadi"], "yechim": "Ustaga murojaat qiling"}
    
    def fuzzy_severity(self, severity_score):
        """Noravshan mantiq bilan jiddiylik darajasini aniqlash (0.0 - 1.0)"""
        for (low, high), description in self.severity_levels.items():
            if low <= severity_score < high:
                return description
        return "Noma'lum daraja"
    
    def multi_symptom_diagnosis(self, symptoms_with_severity):
        """Ko'p simptomli diagnostika"""
        print(f"\n{'='*60}")
        print("DIAGNOSTIKA NATIJASI")
        print(f"{'='*60}")
        
        max_severity = 0
        all_problems = []
        all_solutions = []
        
        for symptom, severity in symptoms_with_severity.items():
            diag = self.diagnose(symptom)
            severity_desc = self.fuzzy_severity(severity)
            
            print(f"\n  Simptom: {symptom}")
            print(f"  Sabab: {diag['sabab']}")
            print(f"  Jiddiylik darajasi: {severity:.1%} - {severity_desc}")
            print(f"  Mumkin bo'lgan muammolar:")
            for p in diag['mumkin_muammolar']:
                print(f"    • {p}")
                all_problems.append(p)
            print(f"  Tavsiya: {diag['yechim']}")
            all_solutions.append(diag['yechim'])
            
            max_severity = max(max_severity, severity)
        
        print(f"\n{'='*60}")
        print(f"UMUMIY BAHO:")
        print(f"  Jiddiylik: {max_severity:.1%}")
        print(f"  Holat: {self.fuzzy_severity(max_severity)}")
        print(f"  Jami aniqlangan muammolar: {len(all_problems)}")
        print(f"{'='*60}")


# Ekspert tizimini yaratish
expert = AvtomobilEkspertTizimi()

# 1-misol: Bitta simptom bilan diagnostika
print("\n--- 1-MISOL: Bitta simptom ---")
diag = expert.diagnose("qizib_ketish")
print(f"Simptom: Dvigatel qizib ketishi")
print(f"Sabab: {diag['sabab']}")
print(f"Mumkin bo'lgan muammolar:")
for p in diag['mumkin_muammolar']:
    print(f"  • {p}")
print(f"Yechim: {diag['yechim']}")

# 2-misol: Ko'p simptomli diagnostika
print("\n\n--- 2-MISOL: Ko'p simptomli diagnostika ---")
simptomlar = {
    "g'alati_tovush": 0.4,    # O'rtacha darajada
    "tormoz_muammosi": 0.8,   # Jiddiy
    "qizib_ketish": 0.3       # Past
}
expert.multi_symptom_diagnosis(simptomlar)

# 3-misol: Juda jiddiy holat
print("\n\n--- 3-MISOL: Jiddiy holat ---")
jiddiy_simptomlar = {
    "tormoz_muammosi": 0.9,   # Juda xavfli
    "elektr_muammo": 0.7      # Jiddiy
}
expert.multi_symptom_diagnosis(jiddiy_simptomlar)


# =====================================================================
# QOSHIMCHA: Noravshan (Fuzzy) mantiq bilan harorat nazorati
# =====================================================================

print("\n\n" + "=" * 70)
print("QOSHIMCHA: Noravshan mantiq bilan xona haroratini nazorat qilish")
print("=" * 70)

class FuzzyTemperatureController:
    """Noravshan mantiq bilan haroratni boshqarish"""
    
    def __init__(self, target_temp=22):
        self.target = target_temp
    
    def fuzzify(self, temperature):
        """Haroratni noravshan qiymatlarga o'tkazish"""
        diff = temperature - self.target
        
        # Membership funksiyalari
        cold = max(0, min(1, (-diff - 2) / 5)) if diff < 0 else 0
        cool = max(0, min(1, -diff / 3)) if -5 < diff <= 0 else (max(0, min(1, (3 + diff) / 3)) if -3 <= diff < 0 else 0)
        normal = max(0, 1 - abs(diff) / 2)
        warm = max(0, min(1, diff / 3)) if 0 < diff <= 5 else (max(0, min(1, (3 - diff) / 3)) if 0 <= diff < 3 else 0)
        hot = max(0, min(1, (diff - 2) / 5)) if diff > 0 else 0
        
        return {
            "Sovuq": round(cold, 2),
            "Salqin": round(cool, 2),
            "Normal": round(normal, 2),
            "Iliq": round(warm, 2),
            "Issiq": round(hot, 2)
        }
    
    def get_action(self, temperature):
        """Haroratga qarab harakat aniqlash"""
        fuzzy = self.fuzzify(temperature)
        diff = temperature - self.target
        
        if diff < -5:
            return "Isitgichni KUCHLI yoqing", fuzzy
        elif diff < -2:
            return "Isitgichni yoqing", fuzzy
        elif diff < 2:
            return "Hech narsa qilmang - normal", fuzzy
        elif diff < 5:
            return "Konditsionerni yoqing", fuzzy
        else:
            return "Konditsionerni KUCHLI yoqing", fuzzy

controller = FuzzyTemperatureController(target_temp=22)

print(f"\nMaqsad harorat: 22°C\n")
print(f"{'Harorat':<12} {'Holat':<35} {'Harakat':<35}")
print("-" * 82)

test_temps = [15, 18, 20, 22, 24, 26, 30]
for temp in test_temps:
    action, fuzzy = controller.get_action(temp)
    # Eng kuchli holatni topish
    max_state = max(fuzzy, key=fuzzy.get)
    print(f"{temp}°C{'':<8} {max_state} ({fuzzy[max_state]:.2f}){'':<15} {action}")


print("\n" + "=" * 70)
print("XULOSA:")
print("- Avtomobil nosozliklarini diagnostika qiluvchi ekspert tizimi yaratildi")
print("- Noravshan mantiq yordamida jiddiylik darajasi aniqlandi")
print("- Ko'p simptomli diagnostika amalga oshirildi")
print("- Harorat nazorati uchun fuzzy controller yaratildi")
print("=" * 70)
