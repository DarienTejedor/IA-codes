#parametros por codigo -------------------------------------------------------------------------------
# def operaciones(operacion, num1, num2):
#     operacion = input("\n¿Que operacion deseas hacer? ")
#     print('El resultado de tu operacion fue: ')
#     if operacion == 'suma':
#         suma = num1 + num2
#         print('tu resultado es ',suma) 
#     elif operacion == 'resta':
#         resta = num1 - num2
#         print('tu resultado es ',resta) 
#     elif operacion == 'multiplicacion':
#         multiplicacion = num1 * num2
#         print('tu resultado es ',multiplicacion) 
#     elif operacion == 'division':
#         division = num1 / num2
#         print('tu resultado es ',division) 

#     # operaciones('suma', 15, 15)
#     # operaciones('resta', 15, 15)
#     # operaciones('multiplicacion', 15, 15)
#     # operaciones('division', 15, 15)

# resultado = operaciones('suma', 40, 15)
# print(resultado)

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

#parametros por input---------------------------------------------

def operaciones():   
    eleccion = int(input('\n¿Que operacion deseas hacer?\n1.sumar\n2.restar\n3.multiplicar\n4.dividir\n'))
    if eleccion == 1:
        num1 = float(input("Ingresa el primer numero "))
        num2 = float(input("Ingresa el segundo numero "))
        operacion = num1 + num2
        print('El resultado de tu suma fue ', operacion)
    elif eleccion == 2:
        num1 = float(input("Ingresa el primer numero "))
        num2 = float(input("Ingresa el segundo numero "))
        operacion = num1 - num2
        print('El resultado de tu resta fue ', operacion)
    elif eleccion == 3:
        num1 = float(input("Ingresa el primer numero "))
        num2 = float(input("Ingresa el segundo numero "))
        operacion = num1 * num2
        print('El resultado de tu multiplicacion fue ', operacion)
    elif eleccion == 4:
        num1 = float(input("Ingresa el primer numero "))
        num2 = float(input("Ingresa el segundo numero "))
        operacion = num1 / num2
        print('El resultado de tu division fue ', operacion)
    else:
        print('valor erroneo')
while True:
    operaciones()

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

#def/funcion por operacion
# def menu():
#     print('\n¿Que operacion deseas hacer?\n1.sumar\n2.restar\n3.multiplicar\n4.dividir\n5.cerrar programa')

# def suma():
#     num1 = float(input("Ingresa el primer numero "))
#     num2 = float(input("Ingresa el segundo numero "))
#     operacion = num1 + num2
#     print('El resultado de tu suma fue ', operacion)

# def resta():
#     num1 = float(input("Ingresa el primer numero "))
#     num2 = float(input("Ingresa el segundo numero "))
#     operacion = num1 - num2
#     print('El resultado de tu resta fue ', operacion)     

# def multiplicacion():
#     num1 = float(input("Ingresa el primer numero "))
#     num2 = float(input("Ingresa el segundo numero "))
#     operacion = num1 * num2
#     print('El resultado de tu multiplicacion fue ', operacion)

# def division():
#     num1 = float(input("Ingresa el primer numero "))
#     num2 = float(input("Ingresa el segundo numero "))
#     operacion = num1 / num2
#     print('El resultado de tu division fue ', operacion)

# while True:
#     menu()
#     eleccion = int(input())
#     if  eleccion == 1:
#         suma()
#     elif eleccion == 2:
#         resta()
#     elif eleccion == 3:
#         multiplicacion()
#     elif eleccion == 4:
#         division()
#     elif eleccion == 5:
#         print('vuelve pronto')
#         break
#     else: 
#         print('valor erroneo')