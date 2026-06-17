# ============================================
#   TALABA BOSHQARUV TIZIMI — OOP bilan
# ============================================

class Shaxs:
    """Asosiy ota klass"""
    def __init__(self, ism, yosh, email):
        self.ism = ism
        self.yosh = yosh
        self.__email = email  # Inkapsulyatsiya

    def email_kor(self):
        return self.__email

    def malumot(self):
        print(f"Ism: {self.ism} | Yosh: {self.yosh} | Email: {self.__email}")


# ============================================
class Talaba(Shaxs):
    """Talaba klassi — Shaxsdan meros oladi"""

    def __init__(self, ism, yosh, email, talaba_id, mutaxassislik):
        super().__init__(ism, yosh, email)
        self.talaba_id = talaba_id
        self.mutaxassislik = mutaxassislik
        self.__baholar = {}  # yashirin

    def baho_qosh(self, fan, baho):
        if 0 <= baho <= 100:
            self.__baholar[fan] = baho
            print(f"✅ {fan}: {baho} ball qo'shildi")
        else:
            print("❌ Baho 0-100 orasida bo'lishi kerak!")

    def orta_baho(self):
        if not self.__baholar:
            return 0
        return sum(self.__baholar.values()) / len(self.__baholar)

    def baholar_kor(self):
        if not self.__baholar:
            print("Hali baho yo'q")
            return
        print(f"\n📊 {self.ism} ning baholari:")
        for fan, baho in self.__baholar.items():
            holat = "✅" if baho >= 55 else "❌"
            print(f"  {holat} {fan}: {baho} ball")
        print(f"  📈 O'rta ball: {self.orta_baho():.1f}")

    def malumot(self):
        super().malumot()
        print(f"ID: {self.talaba_id} | Mutaxassislik: {self.mutaxassislik}")
        print(f"O'rta ball: {self.orta_baho():.1f}")


# ============================================
class Ustoz(Shaxs):
    """Ustoz klassi — Shaxsdan meros oladi"""

    def __init__(self, ism, yosh, email, fan):
        super().__init__(ism, yosh, email)
        self.fan = fan
        self.__talabalar = []

    def talaba_qosh(self, talaba):
        self.__talabalar.append(talaba)
        print(f"✅ {talaba.ism} {self.ism} ning guruhiga qo'shildi")

    def baho_ber(self, talaba, baho):
        talaba.baho_qosh(self.fan, baho)

    def guruh_malumot(self):
        print(f"\n👨‍🏫 Ustoz: {self.ism} | Fan: {self.fan}")
        print(f"Talabalar soni: {len(self.__talabalar)}")
        for t in self.__talabalar:
            print(f"  - {t.ism} ({t.talaba_id}) | O'rta ball: {t.orta_baho():.1f}")


# ============================================
class Universitet:
    """Universitet boshqaruv klassi"""

    def __init__(self, nomi):
        self.nomi = nomi
        self.__talabalar = []
        self.__ustozlar = []

    def talaba_qabul(self, talaba):
        self.__talabalar.append(talaba)
        print(f"🎓 {talaba.ism} {self.nomi} ga qabul qilindi!")

    def ustoz_qabul(self, ustoz):
        self.__ustozlar.append(ustoz)
        print(f"👨‍🏫 {ustoz.ism} {self.nomi} ga ishga olindi!")

    def barcha_talabalar(self):
        print(f"\n{'='*40}")
        print(f"🏛️  {self.nomi} — Talabalar ro'yxati")
        print(f"{'='*40}")
        for t in self.__talabalar:
            print(f"  📌 {t.talaba_id} | {t.ism} | {t.mutaxassislik} | Ball: {t.orta_baho():.1f}")

    def eng_yaxshi_talaba(self):
        if not self.__talabalar:
            print("Talabalar yo'q")
            return
        eng_yaxshi = max(self.__talabalar, key=lambda t: t.orta_baho())
        print(f"\n🏆 Eng yaxshi talaba: {eng_yaxshi.ism} — {eng_yaxshi.orta_baho():.1f} ball")


# ============================================
#   DASTUR ISHLASHI
# ============================================

print("=" * 40)
print("   TALABA BOSHQARUV TIZIMI")
print("=" * 40)

# Universitet yaratish
uni = Universitet("TATU Universiteti")

# Ustozlar yaratish
ustoz1 = Ustoz("Alisher Karimov", 45, "karimov@tatu.uz", "Matematika")
ustoz2 = Ustoz("Dilnoza Yusupova", 38, "yusupova@tatu.uz", "Ingliz tili")

uni.ustoz_qabul(ustoz1)
uni.ustoz_qabul(ustoz2)

# Talabalar yaratish
t1 = Talaba("Ali Rahimov", 19, "ali@gmail.com", "T001", "Dasturlash")
t2 = Talaba("Malika Saidova", 20, "malika@gmail.com", "T002", "Dasturlash")
t3 = Talaba("Jasur Toshmatov", 18, "jasur@gmail.com", "T003", "Kibexavfsizlik")

uni.talaba_qabul(t1)
uni.talaba_qabul(t2)
uni.talaba_qabul(t3)

# Ustozga talabalar qo'shish
ustoz1.talaba_qosh(t1)
ustoz1.talaba_qosh(t2)
ustoz1.talaba_qosh(t3)

ustoz2.talaba_qosh(t1)
ustoz2.talaba_qosh(t2)

# Baho berish
print("\n📝 Baholar berilmoqda...")
ustoz1.baho_ber(t1, 85)
ustoz1.baho_ber(t2, 92)
ustoz1.baho_ber(t3, 67)

ustoz2.baho_ber(t1, 78)
ustoz2.baho_ber(t2, 95)

t3.baho_qosh("Dasturlash", 88)

# Natijalar
t1.baholar_kor()
t2.baholar_kor()
t3.baholar_kor()

# Guruh ma'lumoti
ustoz1.guruh_malumot()

# Barcha talabalar
uni.barcha_talabalar()

# Eng yaxshi talaba
uni.eng_yaxshi_talaba()
