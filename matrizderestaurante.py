#estudiante: Leidy johana Gomez Lozano
#materia: fundamentos de programacion, fase 5
#problema por desarrollar: Matriz del restaurante #2
#codigo: 213022_972


n = 6
menu = []

# Ingresar productos
for i in range(n):

    fila = []

    nombre = input("Ingrese el nombre del producto: ")
    categoria = input("Ingrese la categoria: ")
    precio = float(input("Ingrese el precio base: "))

    # guardar datos en la matriz
    fila.append(nombre)
    fila.append(categoria)
    fila.append(precio)

    menu.append(fila)

# pedir categoria y precio minimo
categoria_objetivo = input("\nIngrese la categoria con descuento: ")
umbral = float(input("Ingrese el precio minimo: "))

# funcion (modulo) para calcular el precio final
def calcular_precio_final(categoria, precio):

    if categoria == categoria_objetivo and precio >= umbral:

        descuento = precio * 0.15
        precio_final = precio - descuento

    else:

        descuento = 0
        precio_final = precio

    return precio_final, descuento

# variables acumuladoras
subtotal = 0
total_descuento = 0
total_final = 0

# mostrar menu
print("\n=========== MENU DEL RESTAURANTE ===========\n")

print("{:<15} {:<15} {:<15} {:<15}".format(
    "NOMBRE",
    "CATEGORIA",
    "PRECIO BASE",
    "PRECIO FINAL"
))

print("-" * 65)

# recorrer la matriz
for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final, descuento = calcular_precio_final(categoria, precio_base)

    # acumuladores
    subtotal += precio_base
    total_descuento += descuento
    total_final += precio_final

    # mostrar productos
    print("{:<15} {:<15} {:<15} {:<15}".format(
        nombre,
        categoria,
        round(precio_base, 2),
        round(precio_final, 2)
    ))

# resultados finales
print("\n----------------------------------------")
print("Subtotal:", round(subtotal, 2))
print("Descuento total:", round(total_descuento, 2))
print("Total final:", round(total_final, 2))