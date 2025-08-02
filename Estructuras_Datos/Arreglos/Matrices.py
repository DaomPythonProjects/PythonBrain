from pprint import pprint

# En Python no es necesario declarar el tamaño al inicio
matriz = []  # Declaración de una matriz vacía
# Listas anidadas
matriz = [[i for i in range(1, 5)] for _ in range(3)]  # Inicialización de una matriz de 3x4 desde 1 - 4

# _ como variable de iteración si no se necesita realmente utilizar el valor de esa variable.
matriz = [[0] * 4 for _ in range(3)]  # Una matriz de 3 filas y 4 columnas de enteros
#matriz = [[0 for i in range(4)] for j in range(3)]  # Equivalente en Python

#matriz_num = [["a"] * 5 for _ in range(2)]  # Una matriz de 2 filas y 5 columnas de cadenas
matriz_num = [[chr(i) for i in range(65, 91)] for j in range(2)]  # Equivalente en Python

matriz_num = [] # Matriz vacia
matriz_num.append([chr(i) for i in range(65, 91)]) # Fila 1
matriz_num.append([chr(i) for i in range(97, 123)]) # Fila 2

matriz3D = [[[0] * 4 for _ in range(3)] for _ in range(2)]  # 2 matrices 3x4 x => 2, y => 3, z => 4
matriz3D = [[[0 for i in range(4)] for j in range(3)] for k in range(2)]  # Equivalente en Python

matriz[1][2] = 10  # Asigna el valor 10 al elemento de la fila 2 y la columna 3 de la matriz "matriz"
matriz_num[0][4] = "Ana"  # Asigna la cadena "Ana" al elemento de la fila 0 y la columna 4 de la matriz "nombres"
matriz_nums = [[i for i in range(1, 6)], [i for i in range(6, 11)], [i for i in range(11, 16)]]

primer_elemento = matriz_nums[0][0]  # 1

print("--- lib pprint ---")
pprint(matriz)

print("--- for ---")
for fila in range(0, len(matriz), 1): # Filas 0, 3, 1
    for columna in range(0, len(matriz[fila]), 1): # Columnas 0, 4, 1
        print(matriz[fila][columna], end=" ") # Imprimir la fila y columna
    print()

print("--- foreach ---")
for fila in matriz_nums:
    for elemento in fila:
        print(elemento, end=" ")
    print()

matriz_new = [[0] * 4 for _ in range(3)]
for fila in range(len(matriz_new)):
    for columna in range(len(matriz_new[fila])):
        matriz_new[fila][columna] = fila * 3 + columna + 1

print("--- Resultado ---")
for fila in matriz_new:
    for elemento in fila:
        print(elemento, end=" ")
    print()

# Distintas dimensiones
print("--- Distintas dimensiones ---")
mtx2 = [list(range(x)) for x in range(5)]
pprint(mtx2)

print("--- Abecedario en 5 * 5 ---")
mtx_abc = [[chr(65 + (x * 5) + i) for i in range(5)] for x in range(5)]
pprint(mtx_abc)
