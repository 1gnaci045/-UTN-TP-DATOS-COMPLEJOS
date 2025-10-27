#Trabajo practico datos complejos
#ejercicio 1 
precios_frutas = {'Banana': 1200, 'Ananá': 2500, 'Melón': 3000, 'Uva':
1450}
precios_frutas['Naranja'] = 1200
precios_frutas['Manzana'] = 1500
precios_frutas['Pera'] = 2300
print(precios_frutas)

#ejercico 2
precios_frutas = {'Banana': 1200,'Ananá': 2500, 'Melón': 3000, 'Uva': 1450, 'Naranja': 1200, 
'Manzana': 1500, 'Pera': 2300}
precios_frutas['Banana'] = 1330
precios_frutas['Manzana'] = 1700
precios_frutas['Melón'] = 2800
print(precios_frutas)

#ejercicio 3
precios_frutas = {
    'Banana': 1330, 
    'Ananá': 2500, 
    'Melón': 2800, 
    'Uva': 1450, 
    'Naranja': 1200, 
    'Manzana': 1700, 
    'Pera': 2300
}
lista_frutas = list(precios_frutas.keys())
print(lista_frutas)

#ejercicio 4
agenda_contactos = {}
print("Bienvendo al agenda telefonica ")
print("-----------------------------------")
for i in range(5):
    nombre = input(f"Ingrese el nombre del contacto {i+1}/5: ")
    numero = input(f"Ingrese el número de {nombre}: ")
    agenda_contactos[nombre] = numero
    print("Contacto guardado...........")

nombre_buscar = input("Ingrese el nombre del contacto que desea buscar: ")
numero_encontrado = agenda_contactos.get(nombre_buscar)
if numero_encontrado:
    print(f"El número de {nombre_buscar} es: {numero_encontrado}")
else:
    print(f"El contacto '{nombre_buscar}' no se encuentra en la agenda.")

#ejercicio 5
frase = input("Ingresa una frase: ")
frase_limpia = frase.lower()
puntuacion = ".,;:!?"
for p in puntuacion:
    frase_limpia = frase_limpia.replace(p, "")
lista_palabras = frase_limpia.split()
palabras_unicas = set(lista_palabras)
print(palabras_unicas)
conteo_palabras = {}
for palabra in lista_palabras:
    conteo_palabras[palabra] = conteo_palabras.get(palabra, 0) + 1
print(conteo_palabras)

#ejercicio 6
alumnos_notas = {}
for i in range(3):
    nombre = input(f"Ingrese el nombre del alumno {i+1}/3: ")
    notas_temp = []
    for j in range(3):
        nota = float(input(f"  Ingrese la nota {j+1}/3 para {nombre}: "))
        notas_temp.append(nota)
        notas_tupla = tuple(notas_temp)
alumnos_notas[nombre] = notas_tupla
print(f"Notas de {nombre} guardadas: {notas_tupla}")
for nombre, notas in alumnos_notas.items():
    suma_total = sum(notas)
    promedio = suma_total / len(notas)
    print(f"El promedio de {nombre} es: {promedio:.2f}")

#ejercicio 7
parcial1 = {101, 102, 103, 104, 105}
parcial2 = {103, 104, 106, 107, 108}
print(f"Alumnos Parcial 1: {parcial1}")
print(f"Alumnos Parcial 2: {parcial2}")
dos_parciales = parcial1 & parcial2
print(f"\nAlumnos que aprobaron los dos parciales: {dos_parciales}")
solo_uno = parcial1 ^ parcial2
print(f"\nAlumnos que aprobaron SOLO UN parcial: {solo_uno}")
todos_alumnos = parcial1 | parcial2
print(f"\nTotal de alumnos que aprobaron al menos un parcial: {todos_alumnos}")

#ejercicio 8
stock_productos = {
    'Manzana': 50,
    'Banana': 70,
    'Naranja': 30
}
print("----menu de gestion de productos----")
bandera:bool=True
while bandera:
    print(''' 
          1) consultar stock
          2) agregar/actualizar producto
          3) salir ''')
    opcion = input("Seleccione una opción:  ")
    if opcion == '1':
        producto = input("Ingrese el nombre del producto a consultar: ").capitalize()
        stock_actual = stock_productos.get(producto)
        if stock_actual is not None:
            print(f"-> El stock de '{producto}' es: {stock_actual} unidades.")
        else:
            print(f"-> ERROR: El producto '{producto}' no se encuentra en el inventario.")

    elif opcion == '2':
        producto = input("Ingrese el nombre del producto: ").capitalize()
        try:
            cantidad = int(input(f"Ingrese la cantidad para '{producto}': "))
            if producto in stock_productos:
                stock_productos[producto] += cantidad
                print(f"-> Stock actualizado. '{producto}' ahora tiene {stock_productos[producto]} unidades.")
            else:
                stock_productos[producto] = cantidad
                print(f"-> Producto nuevo agregado. '{producto}' tiene {cantidad} unidades.")

        except ValueError:
            print("-> ERROR: Debe ingresar un número válido para la cantidad.")

    elif opcion == '3':
        print("cerrando programa...................")
        bandera=False

#ejercicio 9
agenda = {
    ('Lunes', 9): 'Reunión de equipo',
    ('Lunes', 15): 'Entrega TP Programación 1',
    ('Martes', 10): 'Clase de consulta - Programación 1',
    ('Miércoles', 9): 'Reunión con cliente',
    ('Jueves', 14): 'Capacitación de Git',
    ('Viernes', 11): 'Examen - Sistemas Operativos',
    ('Viernes', 19): 'Cierre de cursada',
}
print("Agenda: ")
dia_consulta = input("Ingrese el día que desea consultar (ej: Lunes): ").capitalize()
try:
    hora_consulta = int(input("Ingrese la hora (formato 24hs, ej: 9 o 15): "))
    clave_consulta = (dia_consulta, hora_consulta)
    evento = agenda.get(clave_consulta, "No hay ningún evento programado en ese horario.")
    print(f"Evento para el {dia_consulta} a las {hora_consulta} hs:")
    print(f"{evento}")

except ValueError:
    print("\nERROR: La hora debe ser un número entero (ej: 9 o 15).")


#ejercicio 10
paises_capitales = {
    'Argentina': 'Buenos Aires',
    'España': 'Madrid',
    'Francia': 'París',
    'Japón': 'Tokio'
}
capitales_paises = {}
for pais, capital in paises_capitales.items():
    capitales_paises[capital] = pais
    print(paises_capitales)
    print("Diccionario Invertido: ")
    print(capitales_paises)


