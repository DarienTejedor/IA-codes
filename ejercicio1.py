print("\nBienvenido a esta tienda de manzanas")
nombre = input("¿cual es tu nombre y apellido? ")

print("\nHola",nombre, "eres bienvenido\nTenemos 20 manzanas disponibles por el precio de 5 pesos cada una :D")

manzanas = 20

manzanasCompradas = int(input("¿Cuantas manzanas deseas comprar? "))

if manzanasCompradas > 20:
    print("No tenemos tantas manzanas")
else:
    precio = manzanasCompradas * 5
    print("\nCompraste",manzanasCompradas,"manzanas por el precio de",precio,"pesos, Muchas Gracias")

    totalManzanas = manzanas - manzanasCompradas
    print("Nos quedan",totalManzanas,"manzanas disponibles :D\n")