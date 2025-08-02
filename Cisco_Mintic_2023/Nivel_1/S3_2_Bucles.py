# Bucles en tu código con while
a = 3
while a > 0:
    print(a)
    a = a - 1

# Bucle infinito
# while True:
#     print("Estoy atrapado dentro de un bucle.")

# Almacena el actual número más grande aquí.
largest_number = -999999999

# Ingresa el primer valor.
number = int(input("Introduce un número o escribe -1 para detener: "))

# Si el número no es igual a -1, continuaremos
while number != -1:
    # ¿Es el número más grande que el valor de largest_number?
    if number > largest_number:
        # Sí si, se actualiza largest_number.
        largest_number = number
    # Ingresa el siguiente número.
    number = int(input("Introduce un número o escribe -1 para detener: "))

# Imprime el número más grande.
print("El número más grande es:", largest_number)

# Un programa que lee una secuencia de números
# y cuenta cuántos números son pares y cuántos son impares.
# El programa termina cuando se ingresa un cero.

odd_numbers = 0
even_numbers = 0

# Lee el primer número.
number = int(input("Introduce un número o escribe 0 para detener: "))

# 0 termina la ejecución.
while number != 0:
    # Verificar si el número es impar.
    if number % 2 == 1:
        # Incrementar el contador de números impares odd_numbers.
        odd_numbers += 1
    else:
        # Incrementar el contador de números pares even_numbers.
        even_numbers += 1
    # Leer el siguiente número.
    number = int(input("Introduce un número o escribe 0 para detener: "))

# Imprimir resultados.
print("Conteo de números impares:", odd_numbers)
print("Conteo de números pares:", even_numbers)

counter = 5
#while counter != 0:
while counter:
    print("Dentro del bucle.", counter)
    counter -= 1
print("Fuera del bucle.", counter)

# Bucles en tu código con for
i = 0
while i < 100:
    # do_something()
    i += 1

for i in range(100):
    # do_something()
    pass

for i in range(10):
    print("El valor de i es", i)

for i in range(2, 8):
    print("El valor de i es", i)

for i in range(2, 8, 3):
    print("El valor de i es", i)

for i in range(6, 1, -2):
    print(i, end=" ")  # output: 6, 4, 2

for i in range(1, 1): # función range() está vacío, el bucle no ejecutará su cuerpo en absoluto.
    print("El valor de i es", i)

for i in range(2, 1): # el segundo argumento de range() debe ser mayor que el primero.
    print("El valor de i es", i)

word = "Python"
for letter in word:
    print(letter, end="*")

power = 1
for expo in range(16):
    print("2 a la potencia de", expo, "es", power)
    power *= 2

# Las sentencias break y continue

# break - ejemplo
print("La instrucción break:")
for i in range(1, 6):
    if i == 3:
        break
    print("Dentro del bucle.", i)
print("Fuera del bucle.")

text = "OpenEDG Python Institute"
for letter in text:
    if letter == "P":
        break
    print(letter, end="")

# continue - ejemplo
print("\nLa instrucción continue:")
for i in range(1, 6):
    if i == 3:
        continue
    print("Dentro del bucle.", i)
print("Fuera del bucle.")

text = "pyxpyxpyx"
for letter in text:
    if letter == "x":
        continue
    print(letter, end="")

largest_number = -99999999
counter = 0

while True:
    number = int(input("Ingresa un número o escribe -1 para finalizar el programa: "))
    if number == -1:
        break
    counter += 1
    if number > largest_number:
        largest_number = number

if counter != 0:
    print("El número más grande es", largest_number)
else:
    print("No has ingresado ningún número.")

# El bucle while y el bloque else
i = 1
while i < 5:
    print(i)
    i += 1
else:
    print("else:", i)

# El bucle for y el bloque else
for i in range(5):
    print(i)
else:
    print("else:", i)

i = 111
for i in range(2, 1):
    print(i)
else:
    print("else:", i)