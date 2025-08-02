# Declaración de un arreglo (lista en Python)
# tipoDato[] nombreVector = new tipoDato[tamaño];
# En Python no es necesario declarar el tamaño del vector al inicio

num = []  # Declaración de una lista vacía
num = [0] * 5  # Inicialización con una longitud de 5
print(num)
numeros = [0] * 5  # Declaración e inicialización
numerosPrimos = [11, 7, 5, 3, 2]  # Inicializar con valores
print(numerosPrimos)

# Establecer por posición
edades = [0] * 3
# Los índices empiezan por 0
edades[0] = 18
edades[1] = 12
edades[2] = 15

try:
    edades[3] = 8
    # raise Exception('Esta es mi excepcion')
except (IndexError, ValueError) as inst:
    print("Fuera del índice", inst.args)
except Exception as err:
    print(f"Unexpected {err=}, {type(err)=}")
else: # Si no hay excepcion
    print("NO Fallo nada en la lista")
finally: # Siempre al final
    print("Siempre me ejecuto asi no hayan excepciones")

print(f"La longitud del array es: {len(edades)}\n")

# Recorrer un arreglo con un bucle for
for i in range(0, len(numerosPrimos), 1):
    print(numerosPrimos[i], end=", ")

# Recorrer un arreglo con un bucle for each
# No es más lento en Python, permite modificar el arreglo, hay índice o posición,
# se pueden hacer operaciones con índices, se puede recorrer a la inversa
print("")
for numeroPrimo in numerosPrimos:
    print(f"{numeroPrimo} ", end=", ")

# Recorrer con un bucle while
print("")
i = 0
while i < len(numerosPrimos):
    print(f"{numerosPrimos[i]} ", end=", ")
    i += 1
