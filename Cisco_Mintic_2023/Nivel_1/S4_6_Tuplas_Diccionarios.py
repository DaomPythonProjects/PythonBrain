# tipos de secuencia y mutabilidad
# una secuencia es un tipo de dato que puede ser escaneado por el bucle for.
# Los datos mutables pueden ser actualizados libremente en cualquier momento - a esta operación se le denomina "in situ".
# Una tupla es una secuencia inmutable. Se puede comportar como una lista pero no puede ser modificada en el momento.

# Tuplas
empty_tuple = ()
one_element_tuple_1 = (1,)
one_element_tuple_2 = 1.,  # Sin paréntesis, solo la coma.
tuple_1 = (1, 2, 4, 8)
tuple_2 = 1., .5, .25, .125
my_tuple = (1, 2, True, "una cadena", (3, 4), [5, 6], None)
my_tuple_2 = tuple((1, 2, "cadena"))

print(type(empty_tuple))  # salida: <class 'tuple'>
print(tuple_1)
print(tuple_2)
print(my_tuple)
print(my_tuple_2)

tup = 1, 2, 3,
my_list = list(tup)
print(type(my_list))  # salida: <class 'list'>

t = tuple(my_list)
print(type(t))  # salida: <class 'tuple'>

my_tuple = (1, 10, 100, 1000)

print(my_tuple[0])
print(my_tuple[-1])
print(my_tuple[1:])
print(my_tuple[:-2])

for elem in my_tuple:
    print(elem)

# my_tuple.append(10000)
# del my_tuple[0]
# my_tuple[1] = -10

my_tuple = (1, 10, 100)

t1 = my_tuple + (1000, 10000)
t2 = my_tuple * 3

print(len(t2))
print(t1)
print(t2)
print(10 in my_tuple)
print(-10 not in my_tuple)

var = 123
t1 = (1,)
t2 = (2,)
t3 = (3, var)
t1, t2, t3 = t2, t3, t1
print(t1, t2, t3)

# Diccionarios key : value
dictionary = {
    "gato": "chat",
    "perro": "chien",
    "caballo": "cheval"
}
# Ejemplo 2:
phone_numbers = {'jefe': 5551234567,
                 'Suzy': 22657854310
                 }

empty_dictionary = {}

print(dictionary['cat'] if "cat" in dictionary else None)
print(phone_numbers['Suzy'])

print(dictionary)
print(phone_numbers)
print(empty_dictionary)

dictionary = {"cat": "gato", "perro": "chien", "caballo": "cheval"}
words = ['gato', 'león', 'caballo']

for word in words:
    if word in dictionary:
        print(word, "->", dictionary[word])
    else:
        print(word, "no está en el diccionario")

print("\nList comprehension")
no_existen = [word for word in words if word not in dictionary]
no_existen_2 = [word if word not in dictionary else print(word, "->", dictionary[word]) for word in words]
print("Las siguientes palabras no existen:", no_existen)
print("Las siguientes palabras no existen:", no_existen_2)

# Métodos y funciones de los diccionarios
# El método keys()

dictionary = {"gato": "chat", "perro": "chien", "caballo": "cheval"}

for key in dictionary.keys():
    print(key, "->", dictionary[key])

for spanish, french in dictionary.items():
    print(spanish, "->", french)

# Longitud del diccionario
print(len(dictionary))  # salida: 3

# Copiar diccionario
copy_dictionary = dictionary.copy()

# Modificar, agregar y eliminar valores
dictionary = {"gato": "chat", "perro": "chien", "caballo": "cheval"}

dictionary['gato'] = 'minou'
print(dictionary)

# La función sorted()
dictionary = {"gato": "chat", "perro": "chien", "caballo": "cheval"}
for key in sorted(dictionary.keys()):
    print(key, "->", dictionary[key])

for french in dictionary.values():
    print(french)

# Agregando nuevas claves
dictionary = {"gato": "chat", "perro": "chien", "caballo": "cheval"}

dictionary['cisne'] = 'cygne'
print(dictionary)

dictionary = {"gato": "chat", "perro": "chien", "caballo": "cheval"}

dictionary.update({"pato": "canard"})
print(dictionary)

# Contar repetidos:
tup = 1, 2, 3, 2, 4, 5, 6, 2, 7, 2, 8, 9
duplicates = tup.count(2)
print(duplicates)    # salida: 4

# Eliminado una clave
dictionary = {"gato": "chat", "perro": "chien", "caballo": "cheval"}

del dictionary['perro']
print(dictionary)

dictionary = {"gato": "chat", "perro": "chien", "caballo": "cheval"}

dictionary.popitem()  # eliminar el ultimo elemento de la lista
print(dictionary)  # salida: {'gato': 'chat', 'perro': 'chien'}

dictionary.clear()  # Eliminar todos los elementos de un diccionario

# tuplas y los diccionarios trabajando juntos
school_class = {}

# Unir diccionarios con tupla
d1 = {'Adam Smith': 'A', 'Judy Paxton': 'B+'}
d2 = {'Mary Louis': 'A', 'Patrick White': 'C'}
d3 = {}

for item in (d1, d2):
    d3.update(item)

# Convertir listas o tuplas a diccionarios
colors = (("green", "#008000"), ("blue", "#0000FF"))

colors_dictionary = dict(colors)
print(colors_dictionary)

print(d3)

while True:
    name = input("Ingresa el nombre del estudiante: ")
    if name == '':
        break

    score = int(input("Ingresa la calificación del estudiante (0-10): "))
    if score not in range(0, 11):
        break

    if name in school_class:
        school_class[name] += (score,)
    else:
        school_class[name] = (score,)

for name in sorted(school_class.keys()):
    adding = 0
    counter = 0
    for score in school_class[name]:
        adding += score
        counter += 1
    print(name, ":", adding / counter)
