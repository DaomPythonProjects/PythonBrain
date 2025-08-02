def message(what, number):
    print("Ingresa", what, "número", number)


message("teléfono", 11)
message("precio", 5)
message("número", "number")


def my_function(a, b, c):
    print(a, b, c)


my_function(1, 2, 3)


def introduction(first_name, last_name):
    print("Hola, mi nombre es", first_name, last_name)


introduction("Skywalker", "Luke")
introduction("Quick", "Jesse")
introduction("Kent", "Clark")


# Paso de argumentos de palabra clave
def introduction(first_name, last_name):
    print("Hola, mi nombre es", first_name, last_name)


introduction(first_name="James", last_name="Bond")
introduction(last_name="Skywalker", first_name="Luke")


# Mezclando argumentos posicionales y de palabras clave
def adding(a, b, c):
    print(a, "+", b, "+", c, "=", a + b + c)


# Funciones parametrizadas - más detalles
def introduction(first_name, last_name="Smith"):
    print("Hola, mi nombre es", first_name, last_name)

introduction("Jorge", "Pérez")
introduction("Enrique")
introduction(first_name="Guillermo")

def introduction(first_name="Juan", last_name="González"):
    print("Hola, mi nombre es", first_name, last_name)

introduction()
introduction(last_name="Rodríguez")

def name(first_name, last_name="Pérez"):
    print(first_name, last_name)

name("Andy") # salida: Andy Pérez
name("Bety", "Rodríguez") # salida: Bety Rodríguez (el argumento de palabra clave es reemplazado por "Rodríguez")
