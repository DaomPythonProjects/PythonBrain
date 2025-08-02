# Operadores
var = 0  # Asignando 0 a var
print(var == 0)
print(var != 0)
print(var > 0)
print(var >= 0)

var = 1  # Asignando 1 a var
print(var == 0)
print(var != 0)
print(var <= 0)

# Condiciones y ejecución condicional
sheep_counter = 100
the_weather_is_good = True

if sheep_counter >= 120:  # Evaluar una expresión condicional
    print("sleep_and_dream")  # Ejecutar si la expresión condicional es verdadera

if the_weather_is_good:
    print("go_for_a_walk")
else:
    print("go_to_a_theater")
print("have_lunch")

nice_restaurant_is_found = False
tickets_are_available = True

if the_weather_is_good:
    if nice_restaurant_is_found:
        print("have_lunch")
    else:
        print("eat_a_sandwich")
else:
    if tickets_are_available:
        print("go_to_the_theater")
    else:
        print("go_shopping")

table_is_available = True

if the_weather_is_good:
    print("go_for_a_walk")
elif tickets_are_available:
    print("go_to_the_theater")
elif table_is_available:
    print("go_for_lunch")
else:
    print("play_chess_at_home")

# Se leen dos números
number1 = int(input("Ingresa el primer número: "))
number2 = int(input("Ingresa el segundo número: "))

# Elige el número más grande
if number1 > number2:
    larger_number = number1
else:
    larger_number = number2

# Imprime el resultado
print("El número más grande es:", larger_number)

# Se leen tres números
number1 = int(input("Ingresa el primer número: "))
number2 = int(input("Ingresa el segundo número: "))
number3 = int(input("Ingresa el tercer número: "))

# Asumimos temporalmente que el primer número
# es el más grande.
# Lo verificaremos pronto.
largest_number = number1

# Comprobamos si el segundo número es más grande que el mayor número actual
# y actualiza el número más grande si es necesario.
if number2 > largest_number:
    largest_number = number2

# Comprobamos si el tercer número es más grande que el mayor número actual
# y actualiza el número más grande si es necesario.
if number3 > largest_number:
    largest_number = number3

# Imprime el resultado.
print("El número más grande es:", largest_number)

# Se leen tres números.
number1 = int(input("Ingresa el primer número: "))
number2 = int(input("Ingresa el segundo número: "))
number3 = int(input("Ingresa el tercer número: "))

# Verifica cuál de los números es el mayor
# y pásalo a la variable largest_number.

largest_number = max(number1, number2, number3)

# Imprime el resultado.
print("El número más grande es:", largest_number)


largest_number = -999999999
number = int(input())
if number == -1:
    print(largest_number)
    exit()
if number > largest_number:
    largest_number = number
# Ir a la línea 02


