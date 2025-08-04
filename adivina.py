import random
def numero_dados():
    return random.randint(2,12)
def perdir_predic():
   predic = int(input("\nIngresa tu prediccion\n1.Es par\n2.Es impar\n3.Salir del juego  "))
   return predic
def result(numero, prediccion) :
    par = numero % 2 == 0
    if par and prediccion == 1:
        print("\nGanaste, El numero de los dados fue: ", numero)
    elif not par and prediccion == 2:
        print("\nGanaste, El numero de los dados fue: ", numero)
    else:
        print("\nPerdiste, El numero de los dados fue: ", numero)
while True:
    numero = numero_dados()
    prediccion = perdir_predic()
    if prediccion == 3:
        break
    result(numero, prediccion)
print("Gracias por jugar\n")