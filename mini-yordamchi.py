import random

def salomlashish():
    print("=" * 40)
    print("   PYTHON MINI-YORDAMCHI DASTURIGA XUSH KELIBSIZ!")
    print("=" * 40)
    ism = input("Ismingiz nima? ")
    print(f"\nSalom, {ism}! Keling, birgalikda dasturni sinab ko'ramiz.\n")
    return ism

def kalkulyator():
    print("\n--- ODDIY KALKULYATOR ---")
    try:
        son1 = float(input("Birinchi sonni kiriting: "))
        amal = input("Amalni tanlang (+, -, *, /): ")
        son2 = float(input("Ikkinchi sonni kiriting: "))

        if amal == "+":
            print(f"Natija: {son1} + {son2} = {son1 + son2}")
        elif amal == "-":
            print(f"Natija: {son1} - {son2} = {son1 - son2}")
        elif amal == "*":
            print(f"Natija: {son1} * {son2} = {son1 * son2}")
        elif amal == "/":
            if son2 != 0:
                print(f"Natija: {son1} / {son2} = {son1 / son2:.2f}")
            else:
                print("Xato: Nolga bo'lish mumkin emas!")
        else:
            print("Noto'g'ri amal kiritildi!")
    except ValueError:
        print("Xato: Iltimos, faqat raqam kiriting!")

def son_topish_oyini():
    print("\n--- SON TOPISH O'YINI ---")
    kompyuter_soni = random.randint(1, 20)
    urinishlar = 0
    print("Men 1 dan 20 gacha bir son o'yladim. Uni topishga harakat qiling!")

    while True:
        try:
            taxmin = int(input("Taxminingiz: "))
            urinishlar += 1

            if taxmin < kompyuter_soni:
                print("Kattaroq son ayting ⬆️")
            elif taxmin > kompyuter_soni:
                print("Kichikroq son ayting ⬇️")
            else:
                print(f"🎉 Tabriklayman! Siz {kompyuter_soni} sonini {urinishlar} ta urinishda topdingiz!")
                break
        except ValueError:
            print("Iltimos, butun son kiriting!")

def asosiy_menyu():
    foydalanuvchi = salomlashish()
    
    while True:
        print("\n" + "-" * 30)
        print("Qaysi bo'limni tanlaysiz?")
        print("1. Kalkulyator")
        print("2. Son topish o'yini")
        print("3. Dasturdan chiqish")
        print("-" * 30)

        tanlov = input("Tanlovingiz (1/2/3): ")

        if tanlov == "1":
            kalkulyator()
        elif tanlov == "2":
            son_topish_oyini()
        elif tanlov == "3":
            print(f"\nXayr, {foydalanuvchi}! Kod yozishda davom eting! 🚀")
            break
        else:
            print("Faqat 1, 2 yoki 3 raqamini tanlang.")

if __name__ == "__main__":
    asosiy_menyu()
