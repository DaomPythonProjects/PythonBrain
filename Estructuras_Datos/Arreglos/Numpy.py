import numpy as np

# Utilizando librería numpy
# La librería numpy es muy versátil y puede manejar muchas operaciones similares a las de Arrays en Java
# Aunque no es una traducción directa, estas operaciones son equivalentes y más eficientes en numpy.

# Declaración de arrays
numero_random_np = np.array([3, 0, 4, 7, 6, 12, -1])
arr = np.array(numero_random_np) #
print(arr)  # Salida: [1 2 3 4]


print(numero_random_np.ndim)
print(numero_random_np.shape)

b = np.array([[0, 1, 2], [3, 4, 5]])    # arreglo 2 x 3
print(b)
print(b.ndim)
print(b.ndim)

a = np.arange(10)
b = np.arange(1, 9, 2) # inicio, final (excluido), paso
print(a, b, sep=" - ")

c = np.linspace(0, 1, 6)   # inicio, final, número de puntos
print(c)

d = np.linspace(0, 1, 5, endpoint=False)
print(d)

nombres_random_np = np.array(["Sara", "Milena", "Juliana", "Juan", "Diego", "Carlos", "Pedro"])

# Búsqueda binaria
if "Sara" in nombres_random_np:
    print(f"'Sara' está en el array en la posición {np.where(nombres_random_np == 'Sara')[0][0]}")
else:
    print("'Sara' no está en el array")
# Copiar arrays
print(np.concatenate((nombres_random_np, np.array([""] * 3))))  # Copiar y agregar elementos
print(nombres_random_np[:5])  # Copiar los primeros 5 elementos
sub_array_np = nombres_random_np[:3]
print(sub_array_np)

# Llenar array con un valor
array_llenar_np = np.full(5, 42)
print(array_llenar_np)

# Comparar arrays
a = np.array([1, 2, 3])
b = np.array([1, 2, 3])
print(np.array_equal(a, b))  # True

# Operaciones sobre elementos del array
print((a * 2))

# Comparar matrices
matriz_letras_a_np = np.array([["a", "b", "c"], ["a1", "b1", "c1"], ["a2", "b2", "c2"]])
matriz_letras_b_np = np.array([["a", "b", "c"], ["a1", "b1", "c1"], ["a2", "b2", "c2"]])
print(matriz_letras_a_np)
print(np.array_equal(matriz_letras_a_np, matriz_letras_b_np))  # True



# Declaración e inicialización de arrays
numero_random_1 = np.array([3, 0, 4, 7, 6, 12, -1])
nombres_random = np.array(["Sara", "Milena", "Juliana", "Juan", "Diego", "Carlos", "Pedro"])

print(f"Array de números: {numero_random_1} - Array de nombres: {nombres_random}")

# Ordenar el array numero_random_1
numero_random_1.sort()

# Ordenar el subarray nombres_random desde el índice 0 hasta 6
nombres_random.sort()

print(f"Array de números ordenado: {numero_random_1} - Array de nombres ordenado: {nombres_random}")

# Buscar la posición de "Luisa" en el array nombres_random
posicion_luisa = np.searchsorted(nombres_random, "Luisa")
print(f"Posición de 'Luisa': {posicion_luisa}")

# Copiar arrays con diferentes tamaños
nombres_copia_10 = np.resize(nombres_random, 10)
nombres_copia_5 = np.resize(nombres_random, 5)

print(f"Copia de nombres (10 elementos): {nombres_copia_10}")
print(f"Copia de nombres (5 elementos): {nombres_copia_5}")

# Extraer parte de un array
sub_array = nombres_random[:3]
print(f"Subarray: {sub_array}")

# Llenar todos los elementos de un array con el valor 42
array_llenar = np.full(5, 42)
print(f"Array llenado: {array_llenar}")

# Comparar dos arrays
a = np.array([1, 2, 3])
b = np.array([1, 2, 3])
print(f"¿Son iguales a y b? {np.array_equal(a, b)}")

# Multiplicar cada elemento del array a por 2
a *= 2
print(f"Array a multiplicado por 2: {a}")

# Crear matrices (arrays multidimensionales)
matriz_letras_a = np.array([["a", "b", "c"], ["a1", "b1", "c1"], ["a2", "b2", "c2"]])
matriz_letras_b = np.array([["a", "b", "c"], ["a1", "b1", "c1"], ["a2", "b2", "c2"]])

print("Matriz letras A:")
print(matriz_letras_a)

# Comparar matrices multidimensionales
print(f"¿Son iguales las matrices letras A y B? {np.array_equal(matriz_letras_a, matriz_letras_b)}")
