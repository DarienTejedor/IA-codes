import random
from datetime import datetime

print ("******************************************")
print ("******************************************")
print ("*********      Bienvenidos a     *********")
print ("*********    La Tienda De Ropa   *********")
print ("******************************************")
print ("******************************************")

inventario = {
    "Camisas": 100,
    "Pantalones": 80,
    "Gorras": 50,
    "Medias": 70
}

nombre = input("¿Cual es tu nombre? ")
apellido = input("¿Cual es tu apellido? ")
print("\nHola", nombre, apellido, "eres bienvenido")

compras = []

def mostrar_menu():
    print("\n¿Que quieres realizar?\n1.Ver stock\n2.Comprar un producto\n3.Ver compras hechas\n4.Cerrar el programa ")

def mostrar_stock():
    productosTotales = 0
    for val in inventario.values():
        productosTotales += val
    print("\nNuestro stock es: ")
    for llave, valor in inventario.items():
        print(f"    {llave}: {valor}")
    print("En total tenemos", productosTotales, "productos")

carrito = []
compras = []

def comprar():
    while True:
        eleccion = int(input("\n¿Que quieres comprar/Hacer?\n1.camisas\n2.pantalones\n3.gorras\n4.medias\n5.Ver carro de compras\n"))
        
        if eleccion == 1:
                cantidad = int(input('Cuantas camisas quieres comprar '))
                if cantidad > inventario["Camisas"]:
                        print(f"No tenemos tantas unidades, nos quedan {inventario["Camisas"]} unidades")
                        continue
                else:
                        print(f"Has agregado {cantidad} camisas al carro de compras, para comprar ve a tu carrito ")
                        carrito.append((cantidad,"Camisas"))
                        inventario["Camisas"] -= cantidad 
                        continue 
        if eleccion == 2:
                cantidad = int(input('Cuantos pantalones quieres comprar '))
                if cantidad > inventario["Pantalones"]:
                        print(f"No tenemos tantas unidades, nos quedan {inventario["Pantalones"]} unidades")
                        continue
                else:
                     print(f"Has agregado {cantidad} pantalones al carro de compras, para comprar ve a tu carrito ")
                     carrito.append((cantidad,"Pantalones"))
                     inventario["Pantalones"] -= cantidad
                     continue
        if eleccion == 3:
                cantidad = int(input('Cuantas gorras quieres comprar '))
                if cantidad > inventario["Gorras"]:
                        print(f"No tenemos tantas unidades, nos quedan {inventario["Gorras"]} unidades")
                        continue
                else:
                     print(f"Has agregado {cantidad} gorras al carro de compras, para comprar ve a tu carrito ")
                     carrito.append((cantidad,"Gorras"))
                     inventario["Gorras"] -= cantidad
                     continue
        if eleccion == 4:
                cantidad = int(input('Cuantas medias quieres comprar '))
                if cantidad > inventario["Medias"]:
                        print(f"No tenemos tantas unidades, nos quedan {inventario["Medias"]} unidades")
                        continue
                else:
                     print(f"Has agregado {cantidad} medias al carro de compras, para comprar ve a tu carrito ")
                     carrito.append((cantidad,"Medias"))
                     inventario["Medias"] -= cantidad
                     continue                       
        if eleccion == 5:
                print("El contenido de tu carrito es")
                for productos in carrito:
                        print(f"{productos}")
    
                eleccion = int(input('\n¿Que quieres hacer?\n1.Comprar todo\n2.Seguir comprando'))
                if eleccion == 1:
                        fecha = datetime.now()
                        compras.append((nombre, carrito, fecha))    
                        break
                elif eleccion == 2:
                        continue
                else:
                     print("Respuesta invalida")
        else:
              print("Valor erroneo")


def compras_hechas():
    print("Tus compras hechas son:")
    for compra in compras: 
        print(f"    {compra[0]} compró {compra[1]} en {compra[2]}")

while True:
    mostrar_menu()
    respuesta = int(input())

    if respuesta == 1:
        mostrar_stock()
    elif respuesta == 2:
        comprar()
    elif respuesta == 3:
        compras_hechas()
    elif respuesta == 4: 
        print("Gracias por visitarnos")
        break

ramdom = random.choice(list(inventario))
print(random)