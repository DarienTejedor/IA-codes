while True:

    print("Bienvenido a esta calculadora de dos numeros \n \n Escoje el tipo de opracion que quieres hacer: \n 1.Sumar \n 2.restar \n 3.multiplicar \n 4.dividir")

    eleccion = float(input("Elige una operacion "))

    if eleccion == 1:
        num_1 = float(input("ingresa el primer numero: "))
        num_2 = float(input("ingresa el segundo numero: "))
        operacion = num_1 + num_2
        print("la suma de sus numeros es de ", operacion)
    elif eleccion == 2:
        num_1 = float(input("ingresa el primer numero: "))
        num_2 = float(input("ingresa el segundo numero: "))
        operacion = num_1 - num_2
        print("la resta de sus numeros es de ", operacion)
    elif eleccion == 3:
        num_1 = float(input("ingresa el primer numero: "))
        num_2 = float(input("ingresa el segundo numero: "))
        operacion = num_1 * num_2
        print("la multiplicacion de sus numeros es de ", operacion)
    elif eleccion == 4:
        num_1 = float(input("ingresa el primer numero: "))
        num_2 = float(input("ingresa el segundo numero: "))
        operacion = num_1 / num_2
        print("la division de sus numeros es de ", operacion)
    else:
        print("Escoje una opcion correcta")