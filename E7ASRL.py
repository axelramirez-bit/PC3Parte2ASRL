#ASRL E7
#PC3 Parte 2
Renta = int(input("Introduce su Renta: "))
#Comparacion de tipo impositivo
if Renta < 10000:
    print("Tipo impositivo: 5%")
elif Renta == 10000 and Renta == 20000:
    print("Tipo impositivo: 15%")
elif Renta == 19999 and Renta == 35000:
    print("Tipo impositivo: 20%")
elif Renta == 34999 and Renta == 60000:
    print("Tipo impositivo: 30%")
elif Renta > 60000:
    print("Tipo impositivo: 45%")
