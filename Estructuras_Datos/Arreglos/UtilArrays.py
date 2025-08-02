import operator

numero_random_1 = [3, 0, 4, 7, 6, 12, -1]
nombres_random = ["Sara", "Milena", "Juliana", "Juan", "Diego", "Carlos", "Pedro"]
print(f"{numero_random_1} - {nombres_random}")

# Ordenar arrays
numero_random_1.sort()
nombres_random.sort()
print(f"{numero_random_1} - {nombres_random}")

# Buscar elemento en array ordenado
nombre = "Pedrito"

if nombre in nombres_random:
    print(f"{nombre} si esta en la lista en la posicion: {nombres_random.index(nombre)}")
else:
    print(f"{nombre} NO esta en la lista")

# print(f"{nombre} si esta en la lista en la posicion: {nombres_random.index(nombre)}"
#       if nombre in nombres_random else f"{nombre} NO esta en la lista")


# Copiar arrays
print(nombres_random[:10])
print(nombres_random[:5])
sub_array = nombres_random[:3]
print(sub_array)
#
# # Llenar array con valor
# array_llenar = [42] * 5
# print(array_llenar)
#
# # Comparar arrays
# a = [1, 2, 3]
# b = [1, 2, 3]
# print(a == b)
#
# # Recorrer array
# for numero in a:
#     print(numero, end=" ")
#
# # Matrices
# matriz_letras_a = [["a", "b", "c"], ["a1", "b1", "c1"], ["a2", "b2", "c2"]]
# matriz_letras_b = [["a", "b", "c"], ["a1", "b1", "c1"], ["a2", "b2", "c2"]]
# print()
# print(str(matriz_letras_a))
# print(matriz_letras_a == matriz_letras_b)
#
# # Trabajar con arrays vacíos
# nombres = []
# print(len(nombres) == 0)
# nombres.append("Diego")


#### Ejemplos Equivalentes al ArrayList de Java
# Crear una lista de cadenas
# nombres = ["Marco", "Liseth", "Julian", "Laura", "Carlos"]
# print(f"¿La lista de nombres está vacía?: {len(nombres) == 0}")
#
# # Agregar elementos
# nombres.append("Ana")
# nombres.insert(1, "Juan") # Insertar "Juan" en la posición 1
# nombres.append("Alejandra")
# print("Hola " + nombres[0])
#
# print(nombres)
# print("Unpacking: ", *nombres, sep="/ ")  # Recorrido usando unpacking
#
# print("For usando posiciones de la lista:", end=" ")
# for i in range(len(nombres)):  # Longitud de la lista
#     print(nombres[i], end=", ")
# print()
#
# print("For usando foreach:", end=" ")
# for nombre in nombres:
#     print(nombre, end=", ")
# print()
#
# # Ordenar Array
# nombres.sort()
# print("Nombres  ordenadas:", end=" ")
# for name in nombres:  # Iterar usando foreach
#     print(name, end=", ")
# print()
#
# # Iterar usando iterador
# vector_iterador = iter(nombres)
# while True:  # hasNext() no esta implementado en python
#     try:
#         nombre = next(vector_iterador)  # Obtener el siguiente elemento
#         print(nombre, end=' | ')
#     except StopIteration:  # Lanza excepcion si no hay mas elementos
#         break  # Si no hay más elementos, salir del bucle
#
# for elemento in vector_iterador:
#     print(elemento, end=" / ")  # No muestra elementos... Ya esta al final
#
# # sena_students = [None] * 5 # MAL no es necesario definir capacidad...
# # sena_students = []
# # sena_students.append("Carlos")
# # sena_students.append("Lina")
# sena_students = ["Carlos", "Lina"]
# sena_students.extend(nombres) # Agregar todos los nombres a la lista
# print("\nLos arrays son iguales?:", nombres == sena_students)
#
# for nombre in sena_students:
#     print("Soy:", nombre, end=", ")
#
# print("\nUsando unpacking: ", *nombres, sep=", Soy: ")  # Recorrido usando unpacking
#
#
# print(f"\n{sena_students}")
#
# # Búsqueda
# print()
# print("Hay estudiante pedro:", "Pedro" in sena_students)
# print("Juan esta en la lista:", "Juan" in sena_students)
#
# # any(iterable) => toma un iterable y devuelve True si algún elemento del iterable es evaluado como True
# # map(función, iterable) => toma una función y un iterable y aplica la función a cada elemento del iterable.
# # lambda x: x action => una función lambda, es una pequeña función anónima (sin nombre).
# # print("Juan esta en la lista:", sena_students.index("juan"))  # Case sensitive Error
# print("¿Hay algún nombre igual a 'juan'?: ", any(nombre.lower() == "juan" for nombre in sena_students))
# print("juan esta en la lista:", any(map(lambda nombre: nombre.lower() == "juan", sena_students)))
# print("El primer carlos estan en:", sena_students.index("Carlos"))  # Primera coincidencia
# #invierte la lista sena_student,  Busca la primera ocurrencia de “Carlos”, Resta 1 al índice encontrado para obtener la posición del último “Carlos”
# print("La última posición de 'Carlos' es:", sena_students[::-1].index("Carlos") - 1)
# print("El último Carlos está en:", len(sena_students) - 1 - operator.indexOf(reversed(sena_students), "Carlos"))
# # any(iterable) => devuelve True si todos los elementos del iterable son verdaderos (evaluados como True), de lo contrario, devuelve False
# # Comparar si los datos de nombre estan en la lista de sena_students
# print("¿Todos los nombres están en la lista de estudiantes del Sena?", all(nombre in sena_students for nombre in nombres))
# print(all(map(lambda x: x in sena_students, nombres)))
#
# sublista = sena_students[2:4]
# print("Sublista:", sublista)
# # print("Sublista:", sena_students[2:4])
#
# array_students = sena_students.copy() # Copiar lista
# print("Array:", array_students)
#
# sancocho = [1, 2.1, "Camilo", True, 'f']
# print("Valores en sancocho:", sancocho)
# sancocho[0] = 21  # Reemplazando 1 por 21
# print("Valores en sancocho después de reemplazar:", sancocho[0])
# sancocho.append("Eliminame")
# print("Valores en sancocho:", sancocho)
#
# sancocho.remove("Eliminame")
# del sancocho[4]
# # del sancocho[-1]
# sancocho.pop()  # Eliminar el último elemento
# # sancocho.pop(4)  # Remueve por índice
#
# print("Valores en sancocho:", sancocho)
#
# # nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# nums = list(range(1, 11))
# nums = [n for n in nums if n % 3 != 0]
# print(nums)
# print([n for n in range(1, 11) if n % 3 == 0])

personas = ['Jhon', 'Marcos', 'Maria', 'Ana']
notas = list([2.3, 7, 8, 4.5])

for persona, nota in zip(personas, notas):
    print(f"{persona} - {nota}")

print(list('Diego'))
dir(personas)