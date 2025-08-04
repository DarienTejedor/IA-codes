nombre = input('Cual es tu nombre ')
edad = int(input('Cual es tu edad '))
direccion = input('Cual es tu direccion ')
telefono = int(input('Cual es tu telefono '))

datos = {"Edad": edad,"Direccion": direccion,"Telefono": telefono}
persona = {nombre: datos}

print(persona)
print(f"{nombre} tiene {edad} años, vive en {direccion} y su numero de telefono es {telefono}")