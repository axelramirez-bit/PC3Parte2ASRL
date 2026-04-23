
#ASRL E8
#PC3 Parte 2
PuntacionUsuario = float(input("Introduce su Puntacion: "))
if PuntacionUsuario > 0.0 and PuntacionUsuario < 0.4:
    print("Tipo Nivel: Inaceptable")
elif PuntacionUsuario == 0.4 and PuntacionUsuario < 0.6:
    print("Tipo Nivel: Aceptable")
elif PuntacionUsuario >0.6:
    print("Tipo Nivel: Meritorio")
