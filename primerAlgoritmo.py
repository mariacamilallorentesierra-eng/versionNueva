# Anterior 
# programa para determinar el favoritismo del usuario con escala del 1-5

print("Por favor califica cada género del 1 al 5")

accion = int(input("Acción: "))
comedia = int(input("Comedia: "))
drama = int(input("Drama: "))
ciencia_ficcion = int(input("Ciencia Ficción: "))
terror = int(input("Terror: "))

# Determinar el género favorito
mayor = max(accion, comedia, drama, ciencia_ficcion, terror)

if mayor == accion:
    genero = "Acción"
elif mayor == comedia:
    genero = "Comedia"
elif mayor == drama:
    genero = "Drama"
elif mayor == ciencia_ficcion:
    genero = "Ciencia Ficción"
else:
    genero = "Terror"

print("Tu género favorito es:", genero)

# Programa que recomienda una película según el género favorito

genero = input("Por favor ingresa tu género favorito (Acción, Comedia, Drama, Ciencia Ficción, Terror): ")

if genero == "Acción":
    print("Te recomendamos la pelicula: Misión Imposible")

elif genero == "Comedia":
    print("Te recomendamos la pelicula: Son como niños")

elif genero == "Drama":
    print("Te recomendamos la pelicula: En busca de la felicidad")

elif genero == "Ciencia Ficción":
    print("Te recomendamos la pelicula: Interestelar")

elif genero == "Terror":
    print("Te recomendamos la pelicula: El conjuro")

else:
    print("Por ahora, no tenemos una recomendación para ese género")

# Programa que recomienda un producto relacionado

producto = input("Porfa ingresa el producto que compraste (Celular, Portátil, Televisor, Libro, Consola): ")

if producto == "Celular":
    print("El producto que te recomiendo teniendo en cuenta tu compra es: Audífonos")

elif producto == "Portátil":
    print("El producto que te recomiendo teniendo en cuenta tu compra es: Mouse")

elif producto == "Televisor":
    print("El producto que te recomiendo teniendo en cuenta tu compra es: Barra de sonido")

elif producto == "Libro":
    print("El producto que te recomiendo teniendo en cuenta tu compra es: Lámpara de lectura")

elif producto == "Consola":
    print("El producto que te recomiendo teniendo en cuenta tu compra es: Control adicional")

else:
    print("Por ahora, no tenemos una recomendación para ese producto.")

# Sistema de recomendación simple

nombre = input("Porfa ingresa tu nombre: ")

print("¿Qué información deseas recibir?")
print("1. Recomendación de película")
print("2. Recomendación de producto")

opcion = input("por favor, elige una opción (1 o 2): ")

if opcion == "1":

    genero = input("Ingresa tu género favorito (Acción, Comedia, Drama, Ciencia Ficción, Terror): ")

    if genero == "Acción":
        recomendacion = "Misión Imposible"
    elif genero == "Comedia":
        recomendacion = "Son como niños"
    elif genero == "Drama":
        recomendacion = "En busca de la felicidad"
    elif genero == "Ciencia Ficción":
        recomendacion = "Interestelar"
    elif genero == "Terror":
        recomendacion = "El conjuro"
    else:
        recomendacion = "Aún no tenemos una recomendación para ese género"

    print("Hola", nombre + ", te recomendamos ver:", recomendacion)

elif opcion == "2":

    producto = input("Ingresa el producto que compraste (Celular, Portátil, Televisor, Libro, Consola): ")

    if producto == "Celular":
        recomendacion = "Audífonos"
    elif producto == "Portátil":
        recomendacion = "Mouse"
    elif producto == "Televisor":
        recomendacion = "Barra de sonido"
    elif producto == "Libro":
        recomendacion = "Lámpara de lectura"
    elif producto == "Consola":
        recomendacion = "Control adicional"
    else:
        recomendacion = "Aún no tenemos una recomendación para ese producto"

    print("Hola", nombre + ", te recomendamos comprar:", recomendacion)

else:
    print("Opción no válida")