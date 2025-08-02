# ¿Por qué necesitamos listas?
my_list = [1, None, True, "Soy una cadena", 256, 0]
my_list = [1, 'a', ["lista", 64, [0, 1], False]]

numbers = [10, 5, 7, 2, 1]
print("Contenido de la lista:", numbers)  # Imprimiendo contenido de la lista original.

# Indexación de listas
numbers[0] = 111
print("Nuevo contenido de la lista: ", numbers)  # Contenido actual de la lista.

numbers[1] = numbers[4]  # Copiando el valor del quinto elemento al segundo elemento.
print("Nuevo contenido de la lista:", numbers)  # Imprimiendo el contenido de la lista actual.

# Acceso al contenido de las listas
print(numbers[0]) # Accediendo al primer elemento de la lista.

# La función len()
print("Longitud de la lista:", len(numbers))  # Imprimiendo la longitud de la lista.

# Eliminando elementos de una lista
del numbers[1]  # Eliminando el segundo elemento de la lista.
print("Longitud de la nueva lista:", len(numbers))  # Imprimiendo nueva longitud de la lista.
print("Nuevo contenido de la lista:", numbers)  # Imprimiendo el contenido de la lista actual.
del my_list  # borra la lista entera

#print(numbers[4])
#numbers[4] = 1

# Los índices negativos son legales
numbers = [111, 7, 2, 1]
print(numbers[-1], numbers[-2], sep=", ")

# Agregando elementos a una lista: append() y insert()
numbers.append(4)
print(len(numbers))
print(numbers)

numbers.insert(0, 222)
print(len(numbers))
print(numbers)

my_list = []  # Creando una lista vacía.

for i in range(5):
    my_list.append(i + 1)

print(my_list)

my_list = []  # Creando una lista vacía.

for i in range(5):
    my_list.insert(0, i + 1)

print(my_list)

# Haciendo uso de las listas
my_list = [10, 1, 8, 3, 5]
total = 0

for i in range(len(my_list)):
    total += my_list[i]
print(total)

my_list = [10, 1, 8, 3, 5]
total = 0

for i in my_list:
    total += i
print(total)

my_list = ["blanco", "purpura", "azul", "amarillo", "verde"]

for color in my_list:
    print(color)

# Listas en acción intercambio

my_list = [10, 1, 8, 3, 5]
print(my_list)

my_list[0], my_list[4] = my_list[4], my_list[0]
my_list[1], my_list[3] = my_list[3], my_list[1]

print(my_list)

length = len(my_list)
for i in range(length // 2):
    my_list[i], my_list[length - i - 1] = my_list[length - i - 1], my_list[i]

print(my_list)