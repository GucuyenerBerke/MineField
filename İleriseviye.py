import random
import time

def sayi_al(mesaj, min_val=None, max_val=None, tam_sayi=True):
    while True:
        try:
            if tam_sayi:
                deger = int(input(mesaj))
            else:
                deger = float(input(mesaj))
            
            if min_val is not None and deger < min_val:
                print(f"Hata: {min_val} veya daha büyük bir sayı giriniz.")
                continue
            if max_val is not None and deger > max_val:
                print(f"Hata: {max_val} veya daha küçük bir sayı giriniz.")
                continue
            return deger
        
        except ValueError:
            print("Hata: Lütfen geçerli bir tam sayı giriniz.")

satir = sayi_al("Lütfen satır sayısını giriniz: ", min_val=1)
sutun = sayi_al("Lütfen sütun sayısını giriniz: ", min_val=1)
print()

max_mayin = (satir * sutun) // 2
mayin = sayi_al(f"Mayın sayısını giriniz (1 - {max_mayin}): ", min_val=1, max_val=max_mayin)

tarla = []
for i in range(satir):
    yeni_satir = []
    for j in range(sutun):
        yeni_satir.append("*")
    tarla.append(yeni_satir)

sayac = 0
while sayac < mayin:
    x = random.randint(0, satir - 1)
    y = random.randint(0, sutun - 1)
    if tarla[x][y] == "1":
        continue
    else:
        tarla[x][y] = "1"
        sayac += 1

print()
for row in tarla:
    for x in row:
        print(x, end=" ")
    print()