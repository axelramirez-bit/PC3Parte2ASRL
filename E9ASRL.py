#ASRL E9
#PC3 Parte 2
Edad = int (input("Introduce su edad: "))
if Edad < 4 :
    print("En la sal de juegos Puede entrar: Gratis")
elif Edad >= 4 and Edad <= 18:
    print("En la sal de juegos Puede entrar: Pagando 5€ ")
elif Edad > 18:
    print("En la sal de juegos Puede entrar: Pagando 10€")