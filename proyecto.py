#Juego de adivinar equipos de futbol
import random

print('\n▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬')
print('▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬')
print("▬▬▬▬▬▬ Bienvenido a este juego de adivinar equipos de fútbol ▬▬▬▬▬▬")
print('▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬')
print('▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬')
            
#Definir todos los equipos
equipos = {
    "Barcelona": "España", "Real Madrid": "España", "Valencia": "España", "Atletico de Madrid": "España", "Sevilla": "España",
    "Tottenham": "Inglaterra", "Manchester City": "Inglaterra", "Liverpool": "Inglaterra", "Manchester United": "Inglaterra",
    "Chelsea": "Inglaterra", "Arsenal": "Inglaterra", "Napoli": "Italia", "Juventus": "Italia", "AC Milan": "Italia",
    "Inter Milan": "Italia", "Psg": "Francia", "Bayern Munich": "Alemania", "Dortmund": "Alemania", "Benfica": "Portugal",
    "Porto": "Portugal", "Ajax": "Países Bajos", "Boca Juniors": "Argentina", "River Plate": "Argentina", "America": "Rojo",
    "Bucaramanga": "Amarillo", "Huila": "Amarillo", "Nacional": "Verde", "Tolima": "Vino tinto", "Cali": "Verde", "Pasto": "Rojo",
    "Pereira": "Amarillo y rojo", "Medellin": "Rojo y azul", "Junior": "Rojo y blanco", "Millonarios": "Azul", "Once Caldas": "Blanco",
    "Santa Fe": "Rojo", "Cucuta": "Rojo y negro",
}
#Definir todos los equipos colombianos
equipos_col = {
    "America": "Rojo",
    "Bucaramanga": "Amarillo",
    "Huila": "Amarillo",
    "Nacional": "Verde",
    "Tolima": "Vino tinto",
    "Cali": "Verde",
    "Pasto": "Rojo",
    "Pereira": "Amarillo y rojo",
    "Medellin": "Rojo y azul",
    "Junior": "Rojo y blanco",
    "Millonarios": "Azul",
    "Once Caldas": "Blanco",
    "Santa Fe": "Rojo",
    "Cucuta": "Rojo y negro",
}
#Funcion para visualizar la palabra con las letras ocultas
def mostrar_palabra(palabra, letras_ayuda):
    #palabra: palabra a adivinar
    #letras ayuda: letras ayuda solicitadas por el usuario
    #resultado: muestra el resultado de la palabra con letras ocultas y ayudas
    resultado = ""
    for letra in palabra:
        #si la ayuda a sido activada se agrega esa letra a la palabra
        if letra in letras_ayuda or letra == " ":
            resultado += letra
        #si no se agrega un _
        else:
            resultado += "_"
    return resultado
#Juego de todos los equipos

def juego_general():
    #conjunto que no permite elementos duplicados que almacena las letras ayuda 
    letras_ayuda = set()
    #intentos u oportunidades de ayuda
    oportunidades = 2
    #escojer un equipo random
    equipos_random = random.choice(list(equipos.keys()))
    #valor del equipo random seleccionado
    pais = equipos.get(equipos_random)
    #datos del equipo a adivinar   
    print(f"\nEl equipo tiene {len(equipos_random.split())} palabra/s y {len(equipos_random)} caracteres; (el espacio cuenta como caracter)")
    #Iteracion de la seccion de adivinar 
    while True:
        #funcion de mostrar la palabra y letras ayuda
        print(mostrar_palabra(equipos_random, letras_ayuda))
        #ayudas
        eleccion = input("\n► Si necesitas una pista presiona 1\n► Si necesitas una letra random ingresa 2, solo puedes usarlo dos veces\nIngresa el equipo que creas que es: ")
        #ayuda 1 sobre pais o color del equipo
        if eleccion == "1":
            print(f"\nEl país o color del equipo es: {pais}")
        #ayuda 2 de letras de la/s palabras
        elif eleccion == "2" and oportunidades > 0:  
            #escojer una letra random de la palabra, añadirlas a palabras ayuda y restar oportunidad
            letra_aleatoria = random.choice(equipos_random.replace(" ", ""))#se eliminan los espacios y se escoje un elemento aleatorio
            print(f"\nLetra aleatoria: {letra_aleatoria}")         
            letras_ayuda.add(letra_aleatoria) 
            oportunidades -= 1
        #si ganas, se usa lower para que la respuesta dada se pasen a minusculas ya asi no tener problemas por minus o mayus
        elif eleccion.lower() == equipos_random.lower():
            print("\n¡Felicidades, acertaste!")
            break
        #si todavia no adivinas
        else:
            print("Sigue intentando")
#funcion de juego para equipos colombianos
def juego_colombia():
    letras_ayuda = set()
    oportunidades = 2 
    #escojer un equipo random
    equipos_col_random = random.choice(list(equipos_col.keys()))
    #valor del equipo random seleccionado
    color = equipos_col.get(equipos_col_random)  
    #datos del equipo a adivinar
    print(f"\nEl equipo tiene {len(equipos_col_random.split())} palabra/s y {len(equipos_col_random)} caracteres; (el espacio cuenta como caracter)")
    #Iteracion de la seccion de adivinar 
    while True:
        #funcion de mostrar la palabra y letras ayuda
        print(mostrar_palabra(equipos_col_random, letras_ayuda))
        #ayudas
        eleccion = input("\n► Si necesitas una pista presiona 1\n► Si necesitas una letra random ingresa 2, solo puedes usarlo dos veces\nIngresa el equipo que creas que es: ")
        #ayuda 1 sobre pais o color del equipo
        if eleccion == "1":
            print(f"\nEl color principal del equipo es: {color}")
        #ayuda 2 de letras de la/s palabras
        elif eleccion == "2" and oportunidades > 0:
            #escojer una letra random de la palabra
            letra_aleatoria = random.choice(equipos_col_random.replace(" ", ""))#se eliminan los espacios y se escoje un elemento aleatorio
            print(f"\nLetra aleatoria: {letra_aleatoria}")
            letras_ayuda.add(letra_aleatoria)
            oportunidades -= 1
        #si ganas
        elif eleccion.lower() == equipos_col_random.lower():
            print("\n¡Felicidades, acertaste!")
            break
        #si todavia no adivinas
        else:
            print("Sigue intentando")
#funcion para ver los equipos
def ver_equipos():
    print('▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬ Todos los equipos ▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬')
    for llave, valor in equipos.items():
        print(f"▬ {llave}: {valor}")
    print('▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬ Equipos Colombianos ▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬')
    for llave, valor in equipos_col.items():
        print(f"▬ {llave}: {valor}")
#iterar menu
while True:
    menu = input("\n¿Que quieres hacer?\n   ► 1.Ver los equipos\n   ► 2.Jugar con todos los equipos\n   ► 3.Jugar con solo equipos de Colombia\n   ► 4.Salir del programa\n")
    if menu == "1":
        ver_equipos()
        continue
    elif menu == "2":
        juego_general()
    elif menu == "3":
        juego_colombia()
    elif menu == "4":
        print('Gracias por jugar')
        break
    else:
        print('opcion invalida')