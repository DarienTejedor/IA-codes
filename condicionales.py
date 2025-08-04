#Ejemplo 1, condicional and (y)

nombre = input("Ingresa tu nombre ")
edad = int(input("ingresa tu edad "))

if nombre == "darien" and edad > 30:
    print("Hola", nombre, "tienes mas de 30 años, ya estas mayorcito")
elif nombre == "darien" and edad == 30:
    print("Hola", nombre, "tienes 30 años, no eres ni muy viejo ni muy joven")
elif nombre == "darien" and edad < 30:
    print("Hola", nombre, "tienes menos de  30 años, estan jovencito")
else:
    print("Hola", nombre, "tienes que llamarte darien")

#Ejemplo 2, condicional or (o)
    
nombre = input("Escribe tu nombre ")

if nombre == "darien" or nombre == "alejandro":
    print("me gusta tu nombre ", nombre)
else:
    print("que raro tu nombre, yo solo conozco a darien y alejandro:v")