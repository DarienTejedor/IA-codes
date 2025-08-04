def saludar(hola = input("ingresa tu nombre")):
    print("bienvenido", hola)

saludar()


while True:
    def convertir_C_F(c):
        return(c * 1.8) + 32

    celsius = float(input("ingresa la cantidad de celcius que quieres convertir a farenheir"))
    print(convertir_C_F(celsius))
