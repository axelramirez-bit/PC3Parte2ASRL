#ASRL E2
#PC3 Parte 2
# Guardar la contraseña
contraseña_guardada = "contraseña"
Contraseña =  input("Introduce su Contraseña: ")


# Comparar sin importar mayúsculas o minúsculas
if contraseña_guardada.lower() == Contraseña.lower():
    print("La contraseña es correcta")
else:
    print("La contraseña es incorrecta")