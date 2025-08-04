numero = float(input("\nIngresa un numero del 1 al 100 "))

#Si el numero es menor a 1, imprimir mensaje "Favor de ingresar un numero mayor a 0"
#si el numero es mayor a 100, imprimir mensaje "Favor ingresar un numero menor o igual a 100"
#si el numero si esta entre el 1 y el 100, imprimir el mensaje "¡Muy bien!" El (numero) es una gran opcion


if numero < 1:
    print("Favor de ingresar un numero mayor a 0")
elif numero > 100:
    print("Favor ingresar un numero menor o igual a 100")
else: 
    print("¡Muy bien!",numero, "es una gran opcion\n")


# if numero > 1 and numero < 100:
#     print("Buen numero")
# else:
#     # print("Escoje un numero entre uno y cien")