import random

sozlar = ["apple", "banana", "cherry", "date", "elderberry", "fig", "grape"]
soz = random.choice(sozlar)
tahmin = ["_"] * len(soz)
urinish = 6

print("Hangman o'yiniga xush kelibsiz!")

while urinish > 0 and "_" in tahmin:
    print(" ".join(tahmin))
    harf = input("Harf kiriting: ")
    if len(harf) != 1:
        print("Faqat bitta harf kiriting!")
        continue
    if harf in soz:
        for i in range(len(soz)):
            if soz[i] == harf:
                tahmin[i] = harf
    else:
        urinish -= 1
        print(f"{urinish} urinish qoldi")
print(" ".join(tahmin))
if "_" not in tahmin:
    print("Siz yutdingiz!")
else:
    print(f"Siz yutqazdingiz! To'g'ri javob: {soz}")

def boshlash():
    global sozlar, soz, tahmin, urinish
    sozlar = ["apple", "banana", "cherry", "date", "elderberry", "fig", "grape"]
    soz = random.choice(sozlar)
    tahmin = ["_"] * len(soz)
    urinish = 6

def yangi_oyn():
    javob = input("Yangi o'yin boshlashni xohlaysizmi? (ha/yo'q): ")
    if javob.lower() == "ha":
        boshlash()
        print("Hangman o'yiniga xush kelibsiz!")
        while urinish > 0 and "_" in tahmin:
            print(" ".join(tahmin))
            harf = input("Harf kiriting: ")
            if len(harf) != 1:
                print("Faqat bitta harf kiriting!")
                continue
            if harf in soz:
                for i in range(len(soz)):
                    if soz[i] == harf:
                        tahmin[i] = harf
            else:
                urinish -= 1
                print(f"{urinish} urinish qoldi")
        print(" ".join(tahmin))
        if "_" not in tahmin:
            print("Siz yutdingiz!")
        else:
            print(f"Siz yutqazdingiz! To'g'ri javob: {soz}")
    else:
        print("O'yin tugadi")

yangi_oyn()