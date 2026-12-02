print("*** Arvu numbrid ***")
print()
while True:
    try:
        arv = abs(int(input("Sisesta täisarv => ")))  # Parandamine: puudus üks lõpetav sulg ) rea lõpust
        break
    except ValueError:  # Parandamine: puudus koolon : rea lõpust
        print("See ei ole täisarv")
if arv == 0:  # Parandamine: võrdlemiseks peab kasutama ==
    print("Nulliga pole mõtet midagi teha")
else:
    kogus = 0
    summa = 0  # Parandamine: väärtuse andmiseks peab kasutama =
    suurim = 0  # Parandamine: muutuja suurima numbri hoidmiseks
    b = arv
    while b > 0:
        number = b % 10
        summa += number  # Parandamine: =+ asendas summa viimase numbriga, liitmiseks peab olema +=
        kogus += 1
        if number > suurim:  # Parandamine: kontrollime, kas praegune number on seni leitud suurimast suurem
            suurim = number
        b = b // 10  # Parandamine: rida oli tsüklist väljas, tõstsin treppimisega tsükli sisse
    print("Arvus on", kogus, "numbrit")  # Parandamine: puudus koma muutuja kogus ja sõne "numbrit" vahel
    print("Numbrite summa:", summa)
    print("Suurim number:", suurim)  # Parandamine: väljastame suurima numbri