#ASRL E10
#PC3 Parte 2
PizzaVegeteariana =  input("Introduce si quiere una pizza vegetariana (SI/NO): ")
if  PizzaVegeteariana == "SI":
    print("Ingredientes vegetarianos: ")
    print("Pimiento")
    print("Tofu")
    PizzaIngredientes = input("Introduce el nombre del ingrediente que quiere su pizza vegetariana (Pimiento/Tofu): ")
    print(" Su pizza Vegetariana lleva: mozzarella, tomate y ",PizzaIngredientes)
elif  PizzaVegeteariana == "NO":
    print("Ingredientes no vegetarianos: ")
    print("Peperoni")
    print("Jamón ")
    print("")
    PizzaIngredientes = input("Introduce el nombre del ingrediente que quiere su pizza  (Peperoni/Jamón/Salmón): ")
    print(" Su pizza Vegetariana lleva: mozzarella, tomate y ", PizzaIngredientes)